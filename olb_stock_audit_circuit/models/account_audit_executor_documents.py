from collections import defaultdict

from dateutil.relativedelta import relativedelta

import pytz

from odoo import _, api, fields, models

GROUPS = ("stock_purchase", "unbilled", "unreceived", "manual")


class AccountAuditExecutor(models.AbstractModel):
    _inherit = "account.audit.executor"

    # ST-10 takes the residue of each circuit down to the documents that
    # cause it: the stock entries that hit the purchases, the order lines
    # received and not billed or billed and not received, and the entries by
    # hand. It only reads: what it proposes is left in draft.

    # ------------------------------------------------------------------
    # the groups, shared with the reconciliation of ST-01
    # ------------------------------------------------------------------

    @api.model
    def _audit_circuit_groups(self, company, run, circuit, accounts, rows):
        """The four groups of documents of a circuit, as dicts with
        ``amount`` (what each adds to the residue) and ``details`` (one per
        document). ``rows`` come annotated with their leg and cause."""
        groups = {key: {"amount": 0.0, "details": [], "item_ids": []} for key in GROUPS}
        stock = defaultdict(lambda: {"amount": 0.0, "count": 0, "moves": set()})
        manual = defaultdict(lambda: {"amount": 0.0, "row": None})
        rest = defaultdict(float)
        for row in rows:
            cause = row["cause"]
            if cause == "closing":
                continue
            stock_kind = self._audit_circuit_stock_kind(row)
            if row["kind"] == "purchase" and stock_kind:
                key = (row["product_id"], row["account_id"], stock_kind)
                stock[key]["amount"] += row["balance"]
                stock[key]["count"] += 1
                stock[key]["moves"].add(row["move_id"])
                groups["stock_purchase"]["item_ids"].append(row["id"])
            elif cause == "manual" and row["kind"] in ("purchase", "variation"):
                manual[row["move_id"]]["amount"] += row["balance"]
                manual[row["move_id"]]["row"] = row
                groups["manual"]["item_ids"].append(row["id"])
            else:
                rest[cause] += row["balance"]
        groups["stock_purchase"]["details"] = self._audit_circuit_stock_details(
            company, stock
        )
        groups["manual"]["details"] = [
            {
                "label": _(
                    "%(move)s%(ref)s of %(date)s",
                    move=entry["row"]["move_name"] or "",
                    ref=" (%s)" % entry["row"]["move_ref"]
                    if entry["row"]["move_ref"] else "",
                    date=self._audit_date(entry["row"]["date"]),
                ),
                "amount": entry["amount"],
                "account_id": entry["row"]["account_id"],
                "partner_id": entry["row"]["partner_id"],
                "record_count": 1,
                "res_model": "account.move",
                "res_id": move_id,
            }
            for move_id, entry in manual.items()
            if not company.currency_id.is_zero(entry["amount"])
        ]
        unbilled, unreceived = self._audit_circuit_order_gaps(
            company, run, circuit, accounts, rows
        )
        groups["unbilled"]["details"] = unbilled
        groups["unreceived"]["details"] = unreceived
        for group in groups.values():
            group["details"].sort(key=lambda detail: -abs(detail["amount"]))
            group["amount"] = sum(detail["amount"] for detail in group["details"])
            # What the group adds to the residue of ST-01: all of it, except
            # the order lines in Odoo 19, whose gaps do not move it.
            group["residue_share"] = sum(
                detail.get("residue_share", detail["amount"])
                for detail in group["details"]
            )
        # What is left of each cause of ST-01 once the groups are taken out:
        # the gaps of the order lines come out of the receipts against their
        # bills, where their entries are.
        # A gap the inventory closing of Odoo booked has its entries in that
        # closing, not in the receipts against their bills.
        for key in ("unbilled", "unreceived"):
            for detail in groups[key]["details"]:
                cause = "stock_closing" if detail.get("stock_booked") else "receipt_bill"
                rest[cause] -= detail.get("residue_share", detail["amount"])
        groups["rest"] = rest
        return groups

    @api.model
    def _audit_circuit_stock_kind(self, row):
        """Whether an item of a purchase account comes from the stock: a
        stock move (``move``), a change of value without a move (``value``,
        only in 18) or the reclassification the audit prepared for them."""
        if row["cause"] == "audit_fix":
            return "fix"
        if row["landed"] or row["move_type"] != "entry":
            return False
        if row["stock_move_id"]:
            return "move"
        if row.get("revaluation") or row.get("bill_correction"):
            return "value"
        return False

    @api.model
    def _audit_circuit_stock_details(self, company, stock):
        # Grouped by product category and by the account of the category
        # that put the stock entry in the purchases: that is what has to be
        # corrected so it does not happen again.
        Product = self.env["product.product"].with_company(company)
        Account = self.env["account.account"].with_company(company)
        by_category = defaultdict(
            lambda: {"amount": 0.0, "count": 0, "moves": set(), "product": None}
        )
        for (product_id, account_id, kind), entry in stock.items():
            product = Product.browse(product_id) if product_id else Product
            key = (product.categ_id.id, account_id, kind)
            target = by_category[key]
            target["amount"] += entry["amount"]
            target["count"] += entry["count"]
            target["moves"] |= entry["moves"]
            target["product"] = target["product"] or product
        details = []
        kinds = {
            "move": _("stock moves"),
            "value": _("changes of value"),
            "fix": _("reclassification of the audit"),
        }
        for (category_id, account_id, kind), entry in by_category.items():
            if company.currency_id.is_zero(entry["amount"]):
                continue
            category = self.env["product.category"].with_company(company).browse(
                category_id
            )
            account = Account.browse(account_id)
            field = self._audit_circuit_category_field(category, account)
            names = {
                "category": category.display_name or _("No category"),
                "kind": kinds[kind],
                "account": account.code,
            }
            details.append(
                {
                    "label": _(
                        "%(category)s, %(kind)s: %(account)s is %(field)s of the category",
                        field=field, **names,
                    ) if field else _(
                        "%(category)s, %(kind)s: %(account)s is not an account "
                        "of the category (it comes from the product or the "
                        "location)",
                        **names,
                    ),
                    "amount": entry["amount"],
                    "account_id": account_id,
                    "product_id": entry["product"].id or False,
                    "record_count": len(entry["moves"]),
                    "res_model": "product.category" if category else False,
                    "res_id": category.id or False,
                }
            )
        return details

    @api.model
    def _audit_circuit_category_fields(self):
        # In 19 the category only names the valuation account; the change in
        # stock and the expense hang from that account.
        return [
            ("property_stock_valuation_account_id", _("the stock valuation account")),
            (
                "property_stock_valuation_account_id.account_stock_variation_id",
                _("the change in stock of the valuation account"),
            ),
            (
                "property_stock_valuation_account_id.account_stock_expense_id",
                _("the expense of the valuation account"),
            ),
            ("property_account_expense_categ_id", _("the expense account")),
        ]

    @api.model
    def _audit_circuit_category_field(self, category, account):
        for path, label in self._audit_circuit_category_fields():
            if category and category.mapped(path) == account:
                return label
        return False

    @api.model
    def _audit_circuit_order_gaps(self, company, run, circuit, accounts, rows):
        """Order lines received and not billed, and billed and not received,
        as they stood at the closing date, valued at what the receipt put in
        the stock or at what the bill charged. In Odoo 19 the receipt posts
        nothing and the bill posts the purchase (60) and its change in stock
        (61) together, so these gaps do not move the residue: they are what
        the close has to present."""
        if "purchase.order.line" not in self.env:
            return [], []
        end = self._audit_circuit_cut_off(company, run.date_to)
        order_lines = self._audit_circuit_candidate_lines(company, run, end)
        closings = self._audit_circuit_native_closings(company).filtered(
            lambda move: move.date <= run.date_to)
        closed_until = max(closings.mapped("date")) if closings else None
        unbilled, unreceived = [], []
        for line in order_lines:
            product = line.product_id.with_company(company)
            valuation = product.categ_id.property_stock_valuation_account_id
            if valuation.account_stock_variation_id not in accounts["variation"]:
                continue
            # A dropshipped line never passes through the stock: Odoo posts
            # its bill to the expense, not to the stock account, so it has no
            # receipt to wait for nor stock to present at the close.
            if any(move._is_dropshipped() for move in line.move_ids):
                continue
            received_qty, received_value = self._audit_circuit_received(line, end)
            billed_qty, billed_value = self._audit_circuit_billed(line, run.date_to)
            gap = received_qty - billed_qty
            if abs(gap) < (product.uom_id.rounding or 0.01):
                continue
            if gap > 0 and received_qty:
                value = -received_value * gap / received_qty
                target = unbilled
            elif gap < 0 and billed_qty:
                value = billed_value * -gap / billed_qty
                target = unreceived
            else:
                continue
            value = company.currency_id.round(value)
            if company.currency_id.is_zero(value):
                continue
            # The inventory closing of Odoo already booked the stock of the
            # goods received (or took out what was billed and not received)
            # against the change in stock: then the gap moves the residue,
            # as in 18, and the adjustment only lacks the other side.
            last = self._audit_circuit_last_document_date(line, gap, end, run.date_to)
            booked = bool(closed_until and last and last <= closed_until)
            detail = self._audit_circuit_gap_detail(
                line, value, gap, received_qty, billed_qty,
                residue_share=value if booked else 0.0)
            detail["stock_booked"] = booked
            target.append(detail)
        return unbilled, unreceived

    @api.model
    def _audit_circuit_last_document_date(self, line, gap, end, date_to):
        if gap > 0:
            dates = line.move_ids.filtered(
                lambda move: move.state == "done" and move.date < end).mapped("date")
            return max(dates).date() if dates else None
        dates = line.invoice_lines.filtered(
            lambda aml: aml.parent_state == "posted" and aml.date <= date_to).mapped("date")
        return max(dates) if dates else None

    @api.model
    def _audit_circuit_gap_detail(self, line, value, gap, received_qty, billed_qty, residue_share):
        return {
            "label": _(
                "%(order)s, %(partner)s, %(product)s, ordered on %(date)s: "
                "received %(received)s, billed %(billed)s",
                order=line.order_id.name,
                partner=line.order_id.partner_id.display_name,
                product=line.product_id.display_name,
                date=self._audit_date(line.order_id.date_order.date()),
                received=self._audit_circuit_qty(received_qty),
                billed=self._audit_circuit_qty(billed_qty),
            ),
            "amount": value,
            "residue_share": residue_share,
            "quantity": abs(gap),
            "partner_id": line.order_id.partner_id.commercial_partner_id.id,
            "product_id": line.product_id.id,
            "record_count": 1,
            "res_model": "purchase.order",
            "res_id": line.order_id.id,
            "order_line": line,
        }

    @api.model
    def _audit_circuit_candidate_lines(self, company, run, end):
        # Only the lines that can hold a gap at the closing date: received
        # or billed by then, and either different today or moved after it.
        self.env["stock.move"].flush_model()
        self.env["account.move.line"].flush_model()
        self.env["purchase.order.line"].flush_model()
        self.env.cr.execute(
            """
            SELECT pol.id
              FROM purchase_order_line pol
              JOIN product_product pp ON pp.id = pol.product_id
              JOIN product_template pt ON pt.id = pp.product_tmpl_id
             WHERE pol.company_id = %(company)s
               AND pt.is_storable
               AND (
                    EXISTS (SELECT 1 FROM stock_move m
                             WHERE m.purchase_line_id = pol.id AND m.state = 'done'
                               AND m.date < %(end)s)
                 OR EXISTS (SELECT 1 FROM account_move_line l
                             WHERE l.purchase_line_id = pol.id
                               AND l.parent_state = 'posted' AND l.date <= %(date)s)
               )
               AND (
                    pol.qty_received <> pol.qty_invoiced
                 OR EXISTS (SELECT 1 FROM stock_move m
                             WHERE m.purchase_line_id = pol.id AND m.state = 'done'
                               AND m.date >= %(end)s)
                 OR EXISTS (SELECT 1 FROM account_move_line l
                             WHERE l.purchase_line_id = pol.id
                               AND l.parent_state = 'posted' AND l.date > %(date)s)
               )
            """,
            {"company": company.id, "end": end, "date": run.date_to},
        )
        ids = [row[0] for row in self.env.cr.fetchall()]
        return self.env["purchase.order.line"].sudo().browse(ids)

    @api.model
    def _audit_circuit_move_value(self, move, end):
        # In 19 the value of the move carries its landed costs: what the
        # supplier of the goods owes is the value without them.
        landed = self.env["stock.valuation.adjustment.lines"].sudo().search([
            ("move_id", "=", move.id), ("cost_id.state", "=", "done"),
        ]) if "stock.valuation.adjustment.lines" in self.env else []
        return abs(move.value) - sum(line.additional_landed_cost for line in landed)

    @api.model
    def _audit_circuit_received(self, line, end):
        quantity = value = 0.0
        for move in line.move_ids.filtered(
            lambda move: move.state == "done" and move.date < end
        ):
            if move.location_dest_id.usage == "internal" and move.location_id.usage != "internal":
                sign = 1
            elif move.location_id.usage == "internal" and move.location_dest_id.usage != "internal":
                sign = -1
            else:
                continue
            quantity += sign * move.product_uom._compute_quantity(
                move.quantity, line.product_id.uom_id)
            value += sign * self._audit_circuit_move_value(move, end)
        return quantity, value

    @api.model
    def _audit_circuit_billed(self, line, date_to):
        quantity = value = 0.0
        for invoice_line in line.invoice_lines.filtered(
            lambda aml: aml.parent_state == "posted" and aml.date <= date_to
            and aml.display_type == "product"
        ):
            qty = invoice_line.product_uom_id._compute_quantity(
                invoice_line.quantity, line.product_id.uom_id
            )
            sign = -1 if invoice_line.move_id.move_type == "in_refund" else 1
            quantity += sign * qty
            value += invoice_line.balance
        return quantity, value

    @api.model
    def _audit_circuit_qty(self, quantity):
        return ("%.4f" % quantity).rstrip("0").rstrip(".")

    @api.model
    def _audit_circuit_cut_off(self, company, date_to):
        # The close is the end of the day in the calendar of the company.
        tz = pytz.timezone(
            company.partner_id.tz or self.env.context.get("tz")
            or self.env.user.tz or "UTC"
        )
        return tz.localize(
            fields.Datetime.to_datetime(date_to) + relativedelta(days=1)
        ).astimezone(pytz.utc).replace(tzinfo=None)

    @api.model
    def _audit_circuit_reconciliation(self, company, residue, groups):
        """The residue split to the cent: the four groups, and what is left
        of each cause of the breakdown once they are taken out. What no rule
        recognises is shown as not explained."""
        labels = (
            ("stock_purchase", _("stock entries in the purchases")),
            ("unbilled", _("received and not billed")),
            ("unreceived", _("billed and not received")),
            ("manual", _("entries by hand")),
        )
        currency = company.currency_id
        pieces = [
            _(
                "%(amount)s of %(label)s",
                amount=self._audit_amount(company, groups[key]["residue_share"]),
                label=label,
            )
            for key, label in labels
            if not currency.is_zero(groups[key]["residue_share"])
        ]
        names = self._audit_circuit_cause_names()
        rest = groups["rest"]
        pieces += [
            _(
                "%(amount)s of %(label)s",
                amount=self._audit_amount(company, amount),
                label=names.get(cause, cause),
            )
            for cause, amount in sorted(rest.items(), key=lambda item: -abs(item[1]))
            if cause != "other" and not currency.is_zero(amount)
        ]
        text = _(
            "By document (ST-10): %(residue)s = %(pieces)s; not explained: "
            "%(unexplained)s.",
            residue=self._audit_amount(company, residue),
            pieces=" + ".join(pieces) or self._audit_amount(company, 0.0),
            unexplained=self._audit_amount(company, rest.get("other", 0.0)),
        )
        if not currency.is_zero(groups["stock_purchase"]["residue_share"]):
            text += " " + _(
                "The stock entries in the purchases are part of the residue "
                "where they are: reclassifying them to the change in stock "
                "does not change the residue, it puts each amount in its "
                "account."
            )
        return text

    # ------------------------------------------------------------------
    # ST-10
    # ------------------------------------------------------------------

    @api.model
    def _audit_check_inventory_circuit_documents(self, check, run, company):
        if company.stock_audit_inventory_mode == "periodic":
            return self._audit_not_applicable(
                _(
                    "%(company)s does not keep a perpetual inventory: the "
                    "circuit has no documents to explain.",
                    company=company.display_name,
                )
            )
        circuits = self.env["stock.audit.circuit"]._for_company(company)
        # Same answer as the residue (ST-01) when there is no circuit to read
        # or the inventory method was never given.
        unavailable = self._audit_circuit_unavailable(company, circuits)
        if unavailable:
            return unavailable
        findings = []
        unresolved = []
        for circuit in circuits:
            accounts = {
                kind: circuit._accounts(kind, company)
                for kind in ("purchase", "variation", "linked_cost")
            }
            if not accounts["purchase"] or not accounts["variation"]:
                unresolved.append(
                    _(
                        "The circuit %(circuit)s has no purchase or change in "
                        "stock account mapped.",
                        circuit=circuit.name,
                    )
                )
                continue
            every = accounts["purchase"] | accounts["variation"] | accounts[
                "linked_cost"
            ]
            rows = self._audit_circuit_rows(check, run, company, every)
            self._audit_circuit_annotate(rows, accounts)
            groups = self._audit_circuit_groups(company, run, circuit, accounts, rows)
            for key in GROUPS:
                group = groups[key]
                if not group["details"] or company.currency_id.is_zero(group["amount"]):
                    continue
                builder = getattr(self, "_audit_circuit_document_%s" % key)
                vals = builder(check, run, company, circuit, accounts, group)
                vals["key"] = self._audit_circuit_live_key(
                    check, run, company, "circuit_%s_%s" % (circuit.id, key)
                )
                findings.append(vals)
        if unresolved and not findings:
            return self._audit_not_evaluable(" ".join(unresolved))
        return self._audit_found(findings)

    @api.model
    def _audit_circuit_live_key(self, check, run, company, key):
        # A finding corrected with an entry already posted at the close keeps
        # what it corrected; what shows up later is a new finding.
        Finding = self.env["account.audit.finding"]
        current = key
        for _step in range(50):
            finding = Finding.search(
                [("fingerprint", "=", Finding._build_fingerprint(check, company, current))],
                limit=1,
            )
            move = finding.move_id
            if not (
                finding.state == "corrected"
                and move.state == "posted"
                and move.date <= run.date_to
            ):
                return current
            current = "%s#%s" % (key, move.id)
        return current

    @api.model
    def _audit_circuit_document_base(self, run, company, circuit, group, description):
        details = group["details"]
        lines = [
            {
                name: detail.get(name)
                for name in (
                    "label", "amount", "account_id", "partner_id", "product_id",
                    "quantity", "record_count", "res_model", "res_id",
                )
                if detail.get(name) is not None
            }
            for detail in details
        ]
        return {
            "amount": group["amount"],
            "record_count": len(details),
            "description": description,
            "date": run.date_to,
            "line_vals": lines,
        }

    @api.model
    def _audit_circuit_document_stock_purchase(
        self, check, run, company, circuit, accounts, group
    ):
        amount = group["amount"]
        vals = self._audit_circuit_document_base(
            run, company, circuit, group,
            _(
                "%(circuit)s: stock entries put %(amount)s in the purchases",
                circuit=circuit.name,
                amount=self._audit_amount(company, amount),
            ),
        )
        items = group.get("item_ids") or []
        self._audit_explain(
            vals,
            what=_(
                "Receipts, deliveries, returns or counts whose valuation "
                "entry went to a purchase account instead of the change in "
                "stock: the purchases count goods that were not bought, and "
                "the change in stock misses them."
            ),
            why=_(
                "With a perpetual inventory the purchase is booked by the "
                "bill and the stock entry only moves the change in stock "
                "against the stock."
            ),
            todo=_(
                "Correct the account of the category shown in each line so it "
                "does not happen again; a change of value by hand goes to the "
                "expense account of the category, so when revaluing choose "
                "the change in stock as counterpart. Then prepare the "
                "reclassification of what was already posted from the "
                "purchases to the change in stock. It is an error "
                "correction: it is not reversed."
            ),
            who="accounting",
            verdict="entry",
            note=_(
                "Reclassification without reversal: the stock is right, only "
                "the purchase account was wrong."
            ),
            operation={
                "label": _("Open the journal items"),
                "model": "account.move.line",
                "domain": [("id", "in", items)],
            },
            process=(
                "stock_circuit_reclassify",
                _("Prepare the reclassification in draft"),
            ),
        )
        return vals

    @api.model
    def _audit_circuit_document_unbilled(
        self, check, run, company, circuit, accounts, group
    ):
        amount = group["amount"]
        vals = self._audit_circuit_document_base(
            run, company, circuit, group,
            _(
                "%(circuit)s: %(count)s order lines received and not billed "
                "for %(amount)s at %(date)s",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, -amount),
                date=self._audit_date(run.date_to),
            )
            if len(group["details"]) > 1
            else _(
                "%(circuit)s: %(count)s order line received and not billed "
                "for %(amount)s at %(date)s",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, -amount),
                date=self._audit_date(run.date_to),
            ),
        )
        orders = self.env["purchase.order"].browse(
            {detail["order_line"].order_id.id for detail in group["details"]}
        )
        closing = self._audit_circuit_closing(
            company, circuit, accounts, group, "unbilled"
        )
        self._audit_explain(
            vals,
            what=_(
                "Goods that entered the warehouse and whose bill was not "
                "posted by the closing date: the purchase and the liability "
                "are not in the books yet."
            ),
            why=_(
                "The cost and the liability of goods received belong to the "
                "month they came in (IAS 1.27)."
            ),
            todo=_(
                "Register the bill of each order line. At the close, present "
                "what the bill will book with the closing adjustment "
                "(purchases against bills to be received and, unless the "
                "inventory closing of Odoo already booked it, stock against "
                "the change in stock), which reverses on the first day of the "
                "next month."
            ),
            who="purchasing",
            verdict="closing",
            note=(closing or {}).pop("note", None) or _("It is fixed by registering the bill."),
            operation={
                "label": _("Open the purchase orders"),
                "model": "purchase.order",
                "domain": [("id", "in", orders.ids)],
            },
            closing=closing if closing and closing.get("lines") else None,
        )
        return vals

    @api.model
    def _audit_circuit_document_unreceived(
        self, check, run, company, circuit, accounts, group
    ):
        amount = group["amount"]
        vals = self._audit_circuit_document_base(
            run, company, circuit, group,
            _(
                "%(circuit)s: %(count)s order lines billed and not received "
                "for %(amount)s at %(date)s",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, amount),
                date=self._audit_date(run.date_to),
            )
            if len(group["details"]) > 1
            else _(
                "%(circuit)s: %(count)s order line billed and not received "
                "for %(amount)s at %(date)s",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, amount),
                date=self._audit_date(run.date_to),
            ),
        )
        orders = self.env["purchase.order"].browse(
            {detail["order_line"].order_id.id for detail in group["details"]}
        )
        closing = self._audit_circuit_closing(
            company, circuit, accounts, group, "unreceived"
        )
        self._audit_explain(
            vals,
            what=_(
                "Bills posted by the closing date for goods the warehouse had "
                "not received: goods in transit or a receipt never "
                "validated."
            ),
            why=_(
                "Goods bought and not yet received are stock to be received "
                "at the close."
            ),
            todo=_(
                "Check the receipt of each order line. At the close, present "
                "the goods as stock to be received with the closing "
                "adjustment, which reverses on the first day of the next "
                "month."
            ),
            who="warehouse",
            verdict="closing",
            note=(closing or {}).pop("note", None) or _("It is fixed by validating the receipt."),
            operation={
                "label": _("Open the purchase orders"),
                "model": "purchase.order",
                "domain": [("id", "in", orders.ids)],
            },
            closing=closing if closing and closing.get("lines") else None,
        )
        return vals

    @api.model
    def _audit_circuit_document_manual(
        self, check, run, company, circuit, accounts, group
    ):
        amount = group["amount"]
        vals = self._audit_circuit_document_base(
            run, company, circuit, group,
            _(
                "%(circuit)s: %(count)s entries by hand move %(amount)s of "
                "the purchases or the change in stock",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, amount),
            )
            if len(group["details"]) > 1
            else _(
                "%(circuit)s: %(count)s entry by hand moves %(amount)s of "
                "the purchases or the change in stock",
                circuit=circuit.name,
                count=len(group["details"]),
                amount=self._audit_amount(company, amount),
            ),
        )
        moves = self.env["account.move"].browse(
            [detail["res_id"] for detail in group["details"]]
        )
        self._audit_explain(
            vals,
            what=_(
                "Miscellaneous entries that touch the purchases or the change "
                "in stock without a bill or a stock move behind them."
            ),
            why=_(
                "The purchases and the change in stock only move with their "
                "documents; an entry by hand needs its support."
            ),
            todo=_(
                "Reclassify each entry to where it belongs or keep its "
                "support. The audit does not prepare an entry for them."
            ),
            who="accounting",
            verdict="judgement",
            note=_("Accounting decides entry by entry."),
            operation={
                "label": _("Open the entries"),
                "model": "account.move",
                "domain": [("id", "in", moves.ids)],
            },
        )
        return vals

    # ------------------------------------------------------------------
    # accounts of the adjustments
    # ------------------------------------------------------------------

    @api.model
    def _audit_circuit_role_account(self, company, role_code):
        role = self.env["account.audit.role"].search([("code", "=", role_code)], limit=1)
        Map = self.env["account.audit.role.map"]
        accounts = Map._resolve(company, role) if role else self.env["account.account"]
        preferred = Map._resolve_preferred(company, role) if role else accounts
        # Without a preferred account, the first one of the role: in the PCGE
        # the general subaccount (4211000, 2810000) comes first.
        first = accounts.with_company(company).sorted(lambda account: account.code)[:1]
        return preferred or first, role

    @api.model
    def _audit_circuit_leg_account(self, company, circuit, accounts, kind, product):
        """The account of the leg ``kind`` (purchase or variation) for a
        product: the one its stock account already pairs with when it belongs
        to the circuit, else the preferred account of the role, else the only
        one."""
        candidates = accounts[kind]
        product = product.with_company(company)
        valuation = product.categ_id.property_stock_valuation_account_id
        if kind == "purchase":
            own = (
                valuation.l10n_pe_purchase_account_id
                if "l10n_pe_purchase_account_id" in valuation._fields
                else valuation.browse()
            ) or product._get_product_accounts().get("expense")
        else:
            own = valuation.account_stock_variation_id
        if own and own in candidates:
            return own
        role = circuit.purchase_role_id if kind == "purchase" else circuit.variation_role_id
        preferred = self.env["account.audit.role.map"]._resolve_preferred(company, role)
        if preferred:
            return preferred
        return candidates if len(candidates) == 1 else candidates.browse()

    @api.model
    def _audit_circuit_closing(self, company, circuit, accounts, group, key):
        """The closing adjustment of the order lines, reversed on the first
        day. In Odoo 19 the bill books the stock (20) and, with the Peruvian
        purchase variation, the purchase (60) against the change in stock
        (61): what a bill not yet received adds is the purchase against the
        bills to be received and the stock against the change in stock; a
        bill whose goods did not arrive moves the stock it booked to stock to
        be received (28)."""
        code = "stock_audit_unbilled_payables" if key == "unbilled" else "stock_audit_goods_in_transit"
        counterpart, role = self._audit_circuit_role_account(company, code)
        if not counterpart:
            return {
                "note": _(
                    "The closing adjustment needs an account in the role "
                    "%(role)s of %(company)s: map it in the account roles by "
                    "company.",
                    role=role.name or code,
                    company=company.display_name,
                )
            }
        pairs = defaultdict(float)
        missing = []
        for detail in group["details"]:
            line = detail["order_line"]
            product = line.product_id.with_company(company)
            stock = product.categ_id.property_stock_valuation_account_id
            variation = self._audit_circuit_leg_account(
                company, circuit, accounts, "variation", product)
            if key == "unbilled":
                purchase = self._audit_circuit_leg_account(
                    company, circuit, accounts, "purchase", product)
                if not (purchase and variation and stock):
                    missing.append(line.order_id.name)
                    continue
                value = -detail["amount"]
                pairs[(purchase.id, counterpart.id, False, detail["partner_id"], "purchase")] += value
                if not detail.get("stock_booked"):
                    pairs[(stock.id, variation.id, False, False, "stock")] += value
            else:
                # Booked by the closing of Odoo, the stock already left: what
                # is missing is stock to be received against the change in
                # stock, as in 18.
                credit = variation if detail.get("stock_booked") else stock
                if not credit:
                    missing.append(line.order_id.name)
                    continue
                kind = "transit_booked" if detail.get("stock_booked") else "transit"
                pairs[(counterpart.id, credit.id, False, False, kind)] += detail["amount"]
        if missing:
            return {
                "note": _(
                    "The closing adjustment needs the stock, purchase and "
                    "change in stock accounts of the products of %(orders)s "
                    "(the preferred accounts of the roles of the circuit "
                    "%(circuit)s).",
                    orders=", ".join(sorted(set(missing))[:5]),
                    circuit=circuit.name,
                )
            }
        labels = {
            "purchase": (_("Purchases received and not billed"), _("Bills to be received")),
            "stock": (_("Stock received and not billed"), _("Change in stock of goods received and not billed")),
            "transit": (_("Stock to be received"), _("Stock billed and not received")),
            "transit_booked": (
                _("Stock to be received"),
                _("Change in stock of goods billed and not received"),
            ),
        }
        currency = company.currency_id
        lines = []
        for (debit_id, credit_id, debit_partner, credit_partner, kind), value in pairs.items():
            value = currency.round(value)
            if currency.is_zero(value):
                continue
            debit_label, credit_label = labels[kind]
            lines.append({
                "account_id": debit_id, "label": debit_label, "partner_id": debit_partner,
                "debit": value if value > 0 else 0.0, "credit": -value if value < 0 else 0.0,
            })
            lines.append({
                "account_id": credit_id, "label": credit_label, "partner_id": credit_partner,
                "debit": -value if value < 0 else 0.0, "credit": value if value > 0 else 0.0,
            })
        return {
            "label": _("Present the purchases received and not billed")
            if key == "unbilled"
            else _("Present the goods billed and not received as stock to be received"),
            "lines": lines,
        }

    # ------------------------------------------------------------------
    # the reclassification of the stock entries that hit the purchases
    # ------------------------------------------------------------------

    @api.model
    def _audit_process_stock_circuit_reclassify(self, finding):
        company = finding.company_id
        if finding.move_id and finding.move_id.state != "cancel":
            return {
                "title": _("The reclassification already exists."),
                "skipped": [(finding.move_id.display_name, _("already prepared"))],
            }
        circuit_id = (finding.finding_key or "").split("_")[1:2]
        circuit = self.env["stock.audit.circuit"].browse(
            int(circuit_id[0]) if circuit_id and circuit_id[0].isdigit() else 0
        ).exists()
        if not circuit:
            return {"decide": [(finding.display_name, _("its circuit no longer exists"))]}
        role = circuit.variation_role_id
        Map = self.env["account.audit.role.map"]
        variation = Map._resolve(company, role)
        target = Map._resolve_preferred(company, role) or (
            variation if len(variation) == 1 else variation.browse()
        )
        if not target:
            return {
                "decide": [(
                    finding.display_name,
                    _(
                        "choose the preferred account of the role %(role)s in "
                        "the account roles by company: it is the change in "
                        "stock that receives the reclassification",
                        role=role.name,
                    ),
                )]
            }
        currency = company.currency_id
        by_account = defaultdict(float)
        for line in finding.line_ids:
            if line.account_id:
                by_account[line.account_id] += line.amount
        line_vals = []
        total = 0.0
        for account, amount in by_account.items():
            amount = currency.round(amount)
            if currency.is_zero(amount):
                continue
            total += amount
            # The purchase account gave back what the stock entries put in it.
            line_vals.append((0, 0, {
                "name": _("Stock entries posted to the purchases"),
                "account_id": account.id,
                "debit": -amount if amount < 0 else 0.0,
                "credit": amount if amount > 0 else 0.0,
            }))
        if not line_vals:
            return {"skipped": [(finding.display_name, _("nothing to reclassify"))]}
        line_vals.append((0, 0, {
            "name": _("Change in stock of the stock entries"),
            "account_id": target.id,
            "debit": total if total > 0 else 0.0,
            "credit": -total if total < 0 else 0.0,
        }))
        move = self.env["account.move"].create({
            "move_type": "entry",
            "journal_id": (company.account_audit_journal_id or self.env["account.journal"].search(
                [("type", "=", "general"), ("company_id", "=", company.id)], limit=1)).id,
            "company_id": company.id,
            "date": finding.run_id.date_to or finding.date or fields.Date.context_today(self),
            "ref": _("Reclassification %(code)s %(circuit)s", code=finding.check_id.code,
                     circuit=circuit.name),
            "narration": _(
                "Stock entries posted to the purchases, moved to the change in "
                "stock. Error correction: it is not reversed. Correct the "
                "account of the category so it does not happen again."
            ),
            "audit_finding_id": finding.id,
            "line_ids": line_vals,
        })
        finding.write({"move_id": move.id, "state": "corrected"})
        return {
            "title": _("Reclassification left in draft. Review it and post it."),
            "created": move,
        }
