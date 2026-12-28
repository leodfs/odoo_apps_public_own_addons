from odoo import _, api, models


class AccountAuditExecutor(models.AbstractModel):
    _inherit = "account.audit.executor"

    @api.model
    def _audit_keeps_inventory(self, company):
        # Una compania que nunca valorizo ni movio existencias no tiene
        # circuito que auditar: sus chequeos de inventario no aplican, y
        # decirlo es lo que evita que una empresa de servicios quede con la
        # corrida incompleta para siempre. Se decide por los datos. Del modo
        # de inventario solo cuenta el permanente, que exige valorizar en
        # tiempo real: el periodico es lo que se propone a cualquier compania
        # que no lo hace, lleve o no existencias.
        if company.stock_audit_inventory_mode == "perpetual":
            return True
        # En 19 no hay capas: toda existencia entra por un movimiento de un
        # producto almacenable (como en 18, donde solo estos tenian capas). Un
        # product.value no sirve de indicio, porque es la historia del costo
        # de cualquier producto, tenga o no existencias.
        if self.env["stock.move"].sudo().search_count(
            [
                ("company_id", "=", company.id),
                ("state", "=", "done"),
                ("product_id.is_storable", "=", True),
            ],
            limit=1,
        ):
            return True
        # Un inventario periodico no deja capas: lo que lo delata son los
        # apuntes en las cuentas de sus circuitos.
        accounts = self.env["account.account"]
        for circuit in self.env["stock.audit.circuit"]._for_company(company):
            for kind in ("purchase", "variation", "inventory"):
                accounts |= circuit._accounts(kind, company)
        return bool(
            accounts
            and self.env["account.move.line"].search_count(
                [
                    ("company_id", "=", company.id),
                    ("parent_state", "=", "posted"),
                    ("account_id", "in", accounts.ids),
                ],
                limit=1,
            )
        )

    @api.model
    def _audit_no_inventory(self, company):
        return self._audit_not_applicable(
            _(
                "%(company)s keeps no inventory: it never valued nor moved "
                "any stock.",
                company=company.display_name,
            )
        )

    @api.model
    def _audit_circuit_expected(self, company):
        # Whether the chart of the company posts what is bought and the
        # change in stock it makes to separate accounts, so a circuit must be
        # declared. Odoo's standard valuation does not: localisations that do
        # override this hook.
        return False

    @api.model
    def _audit_circuit_unavailable(self, company, circuits):
        """Return the coverage of a circuit check that cannot read its
        circuits, or None. The periodic inventory is left to each check."""
        if not circuits and not self._audit_circuit_expected(company):
            return self._audit_not_applicable(
                _(
                    "%(company)s has declared no purchase circuit and its "
                    "chart does not need one: Odoo's standard valuation "
                    "posts purchases straight to the stock or expense "
                    "accounts, with no purchases / change in stock pair to "
                    "reconcile. ST-04 compares the stock accounts with the "
                    "stock value, and PU-01 and PU-02 cover the pending "
                    "receipts and bills.",
                    company=company.display_name,
                )
            )
        if not company.stock_audit_inventory_mode:
            return self._audit_not_evaluable(
                _(
                    "%(company)s has not said whether it keeps a perpetual or "
                    "a periodic inventory.",
                    company=company.display_name,
                )
            )
        if not circuits:
            return self._audit_not_evaluable(
                _(
                    "%(company)s keeps a perpetual inventory but has not "
                    "declared a single circuit.",
                    company=company.display_name,
                )
            )
        return None

    @api.model
    def _audit_precheck(self, check, run, company):
        result = super()._audit_precheck(check, run, company)
        if result:
            return result
        branch = self.env.ref(
            "olb_account_audit_engine.branch_inventory", raise_if_not_found=False
        )
        if branch and check.branch_id == branch and not self._audit_keeps_inventory(
            company
        ):
            return self._audit_no_inventory(company)
        return None

    @api.model
    def _audit_check_inventory_circuit_residue(self, check, run, company):
        if company.stock_audit_inventory_mode == "periodic":
            return self._audit_not_applicable(
                _(
                    "%(company)s keeps a periodic inventory, so what was "
                    "bought never passes through the change in stock and the "
                    "difference is not a defect.",
                    company=company.display_name,
                )
            )
        circuits = self.env["stock.audit.circuit"]._for_company(company)
        unavailable = self._audit_circuit_unavailable(company, circuits)
        if unavailable:
            return unavailable
        findings = []
        unresolved = []
        for circuit in circuits:
            result = self._audit_circuit_residue(check, run, company, circuit)
            if isinstance(result, str):
                unresolved.append(result)
            elif result:
                findings.append(result)
        if unresolved and not findings:
            return self._audit_not_evaluable(" ".join(unresolved))
        return self._audit_found(findings)

    @api.model
    def _audit_circuit_residue(self, check, run, company, circuit):
        accounts = {
            kind: circuit._accounts(kind, company)
            for kind in ("purchase", "variation", "linked_cost")
        }
        missing = [
            kind for kind in ("purchase", "variation") if not accounts[kind]
        ]
        if missing:
            return _(
                "The circuit %(circuit)s has no account mapped for %(roles)s.",
                circuit=circuit.name,
                roles=", ".join(self._audit_leg_label(kind) for kind in missing),
            )
        every = accounts["purchase"] | accounts["variation"] | accounts[
            "linked_cost"
        ]
        rows = self._audit_circuit_rows(check, run, company, every)
        if not rows:
            return None
        legs = {"purchase": 0.0, "variation": 0.0, "linked_cost": 0.0}
        causes = {}
        closing = 0.0
        closing_moves = set()
        self._audit_circuit_annotate(rows, accounts)
        for row in rows:
            kind, cause = row["kind"], row["cause"]
            if cause == "closing":
                closing += row["balance"]
                closing_moves.add(row["move_id"])
                continue
            legs[kind] += row["balance"]
            entry = causes.setdefault(
                cause, {"amount": 0.0, "count": 0, "moves": set(), "accounts": {}}
            )
            entry["amount"] += row["balance"]
            entry["count"] += 1
            entry["moves"].add(row["move_id"])
            accounts_ = entry["accounts"]
            accounts_[row["account_id"]] = (
                accounts_.get(row["account_id"], 0.0) + row["balance"]
            )
        residue = sum(legs.values())
        if company.currency_id.is_zero(residue):
            return None
        lines = [
            {
                "label": self._audit_circuit_cause_label(cause, entry),
                # Each cause reads in the account of the circuit that carries
                # most of it, for the findings by account.
                "account_id": max(
                    entry["accounts"],
                    key=lambda account: (abs(entry["accounts"][account]), -account),
                ),
                "amount": entry["amount"],
                "record_count": entry["count"],
                "res_model": "account.move",
                "res_id": sorted(entry["moves"])[0],
            }
            for cause, entry in sorted(
                causes.items(), key=lambda item: -abs(item[1]["amount"])
            )
            if not company.currency_id.is_zero(entry["amount"])
        ]
        domain = [
            ("company_id", "=", company.id),
            ("parent_state", "=", "posted"),
            ("account_id", "in", every.ids),
            ("date", "<=", run.date_to),
        ]
        vals = {
            "key": "circuit_%s" % circuit.id,
            "amount": residue,
            "base_amount": abs(legs["purchase"]),
            "record_count": len(rows),
            "res_model": "account.move.line",
            "res_domain": self._audit_domain_repr(domain),
            "description": self._audit_circuit_description(
                company, circuit, legs, residue, run, causes
            ),
            "date": run.date_to,
            "line_vals": lines,
        }
        biggest = lines[0] if lines else None
        what = _(
            "What was bought (%(purchase)s) against the change it made to "
            "the stock (%(variation)s) leaves %(residue)s, explained to the "
            "cent by the breakdown: each line names the check that fixes "
            "it.",
            purchase=self._audit_amount(company, legs["purchase"]),
            variation=self._audit_amount(company, legs["variation"]),
            residue=self._audit_amount(company, residue),
        )
        if closing_moves:
            what += " " + _(
                "The closing entries of Accounting that reverse on the first "
                "day (%(amount)s) are not measured.",
                amount=self._audit_amount(company, closing),
            )
        self._audit_explain(
            vals,
            what=what,
            why=_(
                "With a perpetual inventory, every purchase reaches the "
                "stock: what is left between purchases and the change in "
                "stock is a document missing or misplaced (IAS 2.10)."
            ),
            todo=_(
                "Work the breakdown from the largest line, in the check it "
                "names; the residue moves by itself as each one is fixed."
            ),
            who="accounting",
            verdict="process",
            note=_(
                "Each cause has its own fix; a single entry against the "
                "residue would hide them."
            ),
            operation={
                "label": _("Open the circuit items"),
                "model": "account.move.line",
                "domain": domain,
            },
        )
        if biggest:
            vals["what_happened"] += " " + _(
                "Largest: %(label)s.", label=biggest["label"]
            )
        groups = self._audit_circuit_groups(company, run, circuit, accounts, rows)
        vals["what_happened"] += "\n" + self._audit_circuit_reconciliation(
            company, residue, groups
        )
        return vals

    @api.model
    def _audit_circuit_annotate(self, rows, accounts):
        # Each item is read once: which leg of the circuit it belongs to and
        # the cause that explains it.
        for row in rows:
            row["kind"] = next(
                (
                    name
                    for name in ("linked_cost", "purchase", "variation")
                    if row["account_id"] in accounts[name].ids
                ),
                "purchase",
            )
            row["cause"] = self._audit_circuit_cause(row, row["kind"])
        return rows

    @api.model
    def _audit_circuit_rows(self, check, run, company, accounts):
        query = """
            SELECT l.id, l.move_id, l.account_id, l.balance, l.display_type,
                   l.product_id, l.quantity,
                   m.partner_id, m.name AS move_name, m.ref AS move_ref,
                   f.finding_key AS audit_key,
                   pt.is_storable AS storable, m.move_type, m.date,
                   j.type AS journal_type,
                   COALESCE(m.audit_closing_excluded, FALSE) AS audit_closing_paired,
                   COALESCE(m.audit_closing_settles, FALSE) AS audit_settles,
                   sm.id AS stock_move_id, sm.is_inventory,
                   sm.purchase_line_id, src.usage AS source_usage,
                   dst.usage AS dest_usage,
                   %(landed)s AS landed,
                   FALSE AS revaluation,
                   FALSE AS bill_correction,
                   EXISTS (
                       SELECT 1 FROM account_move r
                       WHERE r.reversed_entry_id = m.id
                         AND (r.state = 'posted'
                              OR (r.state = 'draft' AND r.auto_post <> 'no'))
                         AND r.date = m.date + 1
                         AND EXTRACT(DAY FROM r.date) = 1
                   ) AS reversed_next_day,
                   EXISTS (
                       SELECT 1 FROM account_move o
                       WHERE o.id = m.reversed_entry_id
                         AND o.state = 'posted'
                         AND m.date = o.date + 1
                         AND EXTRACT(DAY FROM m.date) = 1
                         AND o.move_type = 'entry'
                   ) AS reverses_previous_day
            FROM account_move_line l
            JOIN account_move m ON m.id = l.move_id
            JOIN account_journal j ON j.id = m.journal_id
            LEFT JOIN account_audit_finding f ON f.id = m.audit_finding_id
            -- In 19 the stock move points to its entry, and an entry may
            -- gather several moves: any of them tells where it comes from.
            LEFT JOIN LATERAL (
                SELECT s.id, s.is_inventory, %(purchase_line)s AS purchase_line_id,
                       s.location_id, s.location_dest_id
                FROM stock_move s
                WHERE s.account_move_id = m.id
                ORDER BY s.id
                LIMIT 1
            ) sm ON TRUE
            LEFT JOIN stock_location src ON src.id = sm.location_id
            LEFT JOIN stock_location dst ON dst.id = sm.location_dest_id
            LEFT JOIN product_product pp ON pp.id = l.product_id
            LEFT JOIN product_template pt ON pt.id = pp.product_tmpl_id
            WHERE l.company_id = %(company)s
              AND l.parent_state = 'posted'
              AND l.account_id = ANY(%(accounts)s)
              AND l.date <= %(date)s
        """
        # Landed costs are an optional module: without it no entry is one.
        query = query.replace("%(landed)s", (
            "EXISTS (SELECT 1 FROM stock_landed_cost c "
            "WHERE c.account_move_id = m.id)"
            if "stock.landed.cost" in self.env else "FALSE"
        ))
        # The purchase line of a stock move comes with purchase_stock: without
        # it no receipt has an order.
        query = query.replace("%(purchase_line)s", (
            "s.purchase_line_id"
            if "purchase_line_id" in self.env["stock.move"]._fields else "NULL::integer"
        ))
        params = {
            "company": company.id,
            "accounts": accounts.ids,
            "date": run.date_to,
        }
        if check.excluded_journal_ids:
            query += " AND l.journal_id <> ALL(%(journals)s)"
            params["journals"] = check.excluded_journal_ids.ids
        self.env.cr.execute(query, params)
        rows = self.env.cr.dictfetchall()
        closings = self._audit_circuit_native_closings(company).ids
        for row in rows:
            row["native_closing"] = row["move_id"] in closings
        return rows

    @api.model
    def _audit_circuit_native_closings(self, company):
        """The inventory closings Odoo 19 posts (button Closing of the
        valuation report or its cron): they book the stock of the period
        against its change in stock, so they are neither an entry by hand
        nor something to present again at the close."""
        key = "%s.stock_valuation_closing_ids" % company.id
        ids = self.env["ir.config_parameter"].sudo().get_param(key) or ""
        moves = self.env["account.move"].sudo().browse(
            [int(item) for item in ids.split(",") if item.strip().isdigit()]
        ).exists()
        return moves.filtered(lambda move: move.state == "posted")

    @api.model
    def _audit_circuit_cause(self, row, kind):
        # The order matters: the first rule that matches explains the line.
        # A closing entry of Accounting -dated on the last day of the month
        # and reversed on the first day of the next one- and its reversal
        # present the balance at a close; they are not part of the circuit.
        # A closing adjustment of the audit counts as one only while it is
        # posted together with its reversal.
        # The accrual of a bill to be received is not a
        # presentation: it is the bill at the close, measured like it.
        if not row.get("audit_settles") and (
            row["audit_closing_paired"]
            or (
                (row["reversed_next_day"] or row["reverses_previous_day"])
                and not row["stock_move_id"]
                and row["move_type"] == "entry"
                and row["journal_type"] == "general"
            )
        ):
            return "closing"
        # The reclassification the audit prepared for the stock entries that
        # hit the purchases: it nets them, it is not an entry by hand.
        if (row.get("audit_key") or "").split("#")[0].endswith("_stock_purchase"):
            return "audit_fix"
        if row.get("native_closing"):
            return "stock_closing"
        if kind == "linked_cost":
            return "linked_cost"
        if row["move_type"] in ("in_invoice", "in_refund"):
            if row["display_type"] == "product" and row["storable"]:
                return "receipt_bill"
            return "bill_other"
        if row["landed"]:
            return "landed_cost"
        # The price difference of a bill against its receipt, posted by Odoo
        # when the bill arrives: it belongs with the receipts and their bills.
        if row["bill_correction"]:
            return "receipt_bill"
        if row["revaluation"]:
            return "revaluation"
        if row["stock_move_id"]:
            if row["is_inventory"]:
                return "count"
            if row["source_usage"] == "supplier" or row["dest_usage"] == "supplier":
                return "receipt_bill" if row["purchase_line_id"] else "receipt_no_order"
            if row["source_usage"] == "customer" or row["dest_usage"] == "customer":
                return "customer"
            return "virtual"
        if row["move_type"] == "entry":
            return "manual"
        return "other"

    @api.model
    def _audit_circuit_cause_label(self, cause, entry):
        return _(
            "%(label)s, %(count)s entries",
            label=self._audit_circuit_cause_names().get(cause, cause),
            count=len(entry["moves"]),
        )

    @api.model
    def _audit_circuit_cause_names(self):
        return {
            "count": _("Count results posted to the change in stock (ST-03)"),
            "receipt_no_order": _(
                "Vendor receipts without a purchase order (no bill will "
                "ever match them)"
            ),
            "revaluation": _("Value rewritten by hand (SV-06)"),
            "manual": _("Journal entries by hand"),
            "linked_cost": _("Linked costs not capitalised (A5)"),
            "bill_other": _(
                "Bill lines that are not goods: discounts, services (C3)"
            ),
            "receipt_bill": _(
                "Receipts with a purchase order against their bills: price, "
                "rate or quantity (PU-01, PU-02)"
            ),
            "virtual": _(
                "Moves through inventory, production or transit locations"
            ),
            "landed_cost": _("Landed costs outside the linked costs (A3)"),
            "audit_fix": _(
                "Reclassifications of the stock entries that hit the "
                "purchases, prepared by the audit (ST-10)"
            ),
            "stock_closing": _(
                "Inventory closings of Odoo (the valuation of the period)"
            ),
            "customer": _("Customer returns and deliveries"),
            "other": _("Other entries"),
        }

    @api.model
    def _audit_leg_label(self, kind):
        if kind == "variation":
            return _("Change in stock")
        if kind == "linked_cost":
            return _("Linked costs")
        return _("Purchases")

    @api.model
    def _audit_circuit_description(
        self, company, circuit, legs, residue, run, causes=None
    ):
        text = _(
            "%(circuit)s: %(purchase)s bought against %(variation)s of change "
            "in stock leaves %(residue)s at %(date)s",
            circuit=circuit.name,
            purchase=self._audit_amount(company, legs["purchase"]),
            variation=self._audit_amount(company, legs["variation"]),
            residue=self._audit_amount(company, residue),
            date=self._audit_date(run.date_to),
        )
        if causes:
            text += _(
                ", explained by %(count)s causes",
                count=len(
                    [c for c in causes.values() if not company.currency_id.is_zero(c["amount"])]
                ),
            )
        if legs["purchase"] and abs(legs["variation"]) < abs(
            legs["purchase"]
        ) * 0.1:
            text += _(
                ". The change in stock barely moves against the purchases, "
                "so this circuit is probably not being kept and the figure is "
                "not a defect"
            )
        return text
