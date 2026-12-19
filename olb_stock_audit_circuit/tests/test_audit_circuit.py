from unittest.mock import patch

from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.exceptions import ValidationError
from odoo.tests import tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestAuditCircuit(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The texts and amounts asserted below are the English ones: a database installed in
        # another language must not change them.
        cls.env["res.lang"]._activate_lang("en_US")
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        # olb_stock_valuation_edit_lock, when installed, reserves inventory adjustments
        # and manual costs to a guarded group: this test is not about it
        with mute_logger("odoo.addons.olb_stock_valuation_edit_lock.models.ir_config_parameter"):
            cls.env["ir.config_parameter"].sudo().set_param(
                "olb_stock.valuation_edit_lock_disabled", "True")
        cls.check = cls.env.ref(
            "olb_stock_audit_circuit.check_inventory_circuit_residue"
        )
        cls.company.account_audit_ok = True
        cls.journal = cls.company_data["default_journal_misc"]
        cls.purchase_role = cls._role("test_purchase", "Purchases")
        cls.variation_role = cls._role("test_variation", "Change in stock")
        cls.linked_role = cls._role("test_linked", "Linked costs")
        cls.purchase_account = cls._account("AUD601", "Purchases", "expense")
        cls.variation_account = cls._account(
            "AUD611", "Change in stock", "expense"
        )
        cls.linked_account = cls._account("AUD609", "Linked costs", "expense")
        cls._map(cls.purchase_role, cls.purchase_account)
        cls._map(cls.variation_role, cls.variation_account)
        cls._map(cls.linked_role, cls.linked_account)

    @classmethod
    def _role(cls, code, name):
        return cls.env["account.audit.role"].create(
            {"code": code, "name": name}
        )

    @classmethod
    def _account(cls, code, name, account_type):
        return cls.env["account.account"].create(
            {
                "name": name,
                "code": code,
                "account_type": account_type,
                "company_ids": [(6, 0, cls.company.ids)],
            }
        )

    @classmethod
    def _map(cls, role, account):
        return cls.env["account.audit.role.map"].create(
            {
                "company_id": cls.company.id,
                "role_id": role.id,
                "account_ids": [(6, 0, account.ids)],
            }
        )

    def _circuit(self, name="Merchandise", company=None, linked=True):
        return self.env["stock.audit.circuit"].create(
            {
                "company_id": (company or self.company).id,
                "name": name,
                "purchase_role_id": self.purchase_role.id,
                "variation_role_id": self.variation_role.id,
                "linked_cost_role_id": self.linked_role.id if linked else False,
            }
        )

    def _post(self, debit_account, credit_account, amount):
        move = self.env["account.move"].create(
            {
                "move_type": "entry",
                "journal_id": self.journal.id,
                "date": "2026-06-15",
                "line_ids": [
                    (0, 0, {"account_id": debit_account.id, "debit": amount,
                            "credit": 0.0}),
                    (0, 0, {"account_id": credit_account.id, "debit": 0.0,
                            "credit": amount}),
                ],
            }
        )
        move.action_post()
        return move

    def _run(self, companies=None):
        run = self.env["account.audit.run"].create(
            {
                "company_ids": [(6, 0, (companies or self.company).ids)],
                "date_from": "2026-01-01",
                "date_to": "2026-12-31",
                "check_ids": [(6, 0, self.check.ids)],
            }
        )
        run.action_run()
        return run

    def _coverage(self, run, company=None):
        company = company or self.company
        return run.coverage_ids.filtered(
            lambda c, co=company: c.company_id == co
        )

    def test_a_company_that_has_not_said_how_it_keeps_stock(self):
        # Valoriza existencias pero no dijo si su inventario es permanente o
        # periodico: sin eso el residuo no se puede leer.
        self.company.stock_audit_inventory_mode = False
        product = self.env["product.product"].create(
            {"name": "Stocked", "is_storable": True}
        )
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.company.id)], limit=1
        )
        self.env["stock.quant"].with_context(inventory_mode=True).create(
            {
                "product_id": product.id,
                "location_id": warehouse.lot_stock_id.id,
                "inventory_quantity": 1.0,
            }
        ).action_apply_inventory()
        self._circuit()
        run = self._run()
        coverage = self._coverage(run)
        self.assertEqual(coverage.status, "not_evaluable")
        self.assertFalse(run.complete)

    def test_a_company_without_any_stock_does_not_apply(self):
        self.company.stock_audit_inventory_mode = False
        run = self._run()
        self.assertEqual(self._coverage(run).status, "not_applicable")
        self.assertTrue(run.complete)

    def test_a_periodic_inventory_does_not_get_a_finding_of_millions(self):
        self.company.stock_audit_inventory_mode = "periodic"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            11_000_000.0,
        )
        run = self._run()
        coverage = self._coverage(run)
        self.assertEqual(coverage.status, "not_applicable")
        self.assertFalse(run.finding_ids)
        self.assertTrue(run.complete)

    def _run_both(self):
        # The residue (ST-01) and its documents (ST-10) in the same run.
        documents = self.env.ref(
            "olb_stock_audit_circuit.check_inventory_circuit_documents"
        )
        run = self.env["account.audit.run"].create(
            {
                "company_ids": [(6, 0, self.company.ids)],
                "date_from": "2026-01-01",
                "date_to": "2026-12-31",
                "check_ids": [(6, 0, (self.check | documents).ids)],
            }
        )
        run.action_run()
        coverage = self._coverage(run)
        return run, {
            check: coverage.filtered(lambda c, ch=check: c.check_id == ch)
            for check in (self.check, documents)
        }

    def _expect_circuits(self):
        executor = type(self.env["account.audit.executor"])
        return patch.object(
            executor, "_audit_circuit_expected", lambda self, company: True
        )

    def test_a_perpetual_company_with_no_circuit_does_not_apply(self):
        # Odoo's standard valuation has no purchases / change in stock pair:
        # without a circuit there is nothing to reconcile, and the run must
        # be able to end complete.
        self.company.country_id = self.env.ref("base.us")
        self.company.stock_audit_inventory_mode = "perpetual"
        run, coverages = self._run_both()
        for coverage in coverages.values():
            self.assertEqual(coverage.status, "not_applicable")
            self.assertIn("ST-04", coverage.reason)
        self.assertTrue(run.complete)

    def test_an_unanswered_method_without_a_circuit_does_not_apply(self):
        self.company.country_id = self.env.ref("base.us")
        self.company.stock_audit_inventory_mode = False
        product = self.env["product.product"].create(
            {"name": "Stocked", "is_storable": True}
        )
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.company.id)], limit=1
        )
        self.env["stock.quant"].with_context(inventory_mode=True).create(
            {
                "product_id": product.id,
                "location_id": warehouse.lot_stock_id.id,
                "inventory_quantity": 1.0,
            }
        ).action_apply_inventory()
        run, coverages = self._run_both()
        for coverage in coverages.values():
            self.assertEqual(coverage.status, "not_applicable")
            self.assertIn("ST-04", coverage.reason)
        self.assertTrue(run.complete)

    def test_a_company_that_needs_circuits_and_declared_none(self):
        # A chart with its own purchase and change in stock accounts (the
        # localisation says so) still has to declare its circuits.
        self.company.stock_audit_inventory_mode = "perpetual"
        with self._expect_circuits():
            run, coverages = self._run_both()
        for coverage in coverages.values():
            self.assertEqual(coverage.status, "not_evaluable")
            self.assertIn("single circuit", coverage.reason)
        self.assertFalse(run.complete)

    def test_both_checks_ask_for_the_inventory_method(self):
        # The residue and its documents give the same answer when the
        # inventory method was never given.
        self.company.stock_audit_inventory_mode = False
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            100.0,
        )
        run, coverages = self._run_both()
        for coverage in coverages.values():
            self.assertEqual(coverage.status, "not_evaluable")
            self.assertIn("perpetual or a periodic", coverage.reason)

    def test_a_declared_circuit_is_read_whatever_the_hook_says(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            1_000.0,
        )
        # A later run takes over the findings of the earlier one: read each
        # run before the next.
        results = []
        for expected in (False, True):
            with patch.object(
                type(self.env["account.audit.executor"]),
                "_audit_circuit_expected",
                lambda self, company, expected=expected: expected,
            ):
                run, coverages = self._run_both()
            results.append((
                [c.status for c in coverages.values()],
                sorted(run.finding_ids.mapped("amount")),
            ))
        self.assertEqual(results[0][0][0], "found")
        self.assertEqual(results[0][1], [1_000.0, 1_000.0])
        self.assertEqual(results[0], results[1])

    def test_a_closed_circuit_comes_out_clean(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        self._post(
            self.company_data["default_account_receivable"],
            self.variation_account,
            5_000.0,
        )
        run = self._run()
        self.assertEqual(self._coverage(run).status, "clean")

    def test_the_residue_carries_its_breakdown_by_leg(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        self._post(
            self.company_data["default_account_receivable"],
            self.variation_account,
            4_000.0,
        )
        self._post(
            self.linked_account,
            self.company_data["default_account_payable"],
            300.0,
        )
        run = self._run()
        finding = run.finding_ids
        self.assertEqual(finding.amount, 1_300.0)
        # The breakdown is the residue by cause, and it adds up to the cent.
        self.assertAlmostEqual(sum(finding.line_ids.mapped("amount")), 1_300.0)
        linked = finding.line_ids.filtered(lambda line: "(A5)" in line.label)
        self.assertEqual(linked.amount, 300.0)
        manual = finding.line_ids - linked
        self.assertEqual(manual.amount, 1_000.0)
        self.assertEqual(finding.verdict, "process")
        self.assertFalse(finding.can_prepare_entry)

    def test_each_cause_reads_in_the_account_that_carries_it(self):
        # The cause lines carry the account of the circuit that holds
        # most of them, not the payable of their example bill.
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        self._post(
            self.company_data["default_account_receivable"],
            self.variation_account,
            4_000.0,
        )
        self._post(
            self.linked_account,
            self.company_data["default_account_payable"],
            300.0,
        )
        finding = self._run().finding_ids
        linked = finding.line_ids.filtered(lambda line: "(A5)" in line.label)
        self.assertEqual(linked.account_id, self.linked_account)
        manual = finding.line_ids - linked
        self.assertEqual(manual.account_id, self.purchase_account)
        self.assertNotIn(
            self.company_data["default_account_payable"],
            finding.line_ids.account_id,
        )

    def _linked_cost_and_accrual(self, settles):
        # The landed cost of the month credits the 609 and
        # its bill comes the next month; the audit accrues it at the close
        # (609 against 4211) and reverses it on the first day.
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.company_data["default_account_receivable"],
            self.linked_account,
            300.0,
        )
        accrual = self.env["account.move"].create(
            {
                "move_type": "entry",
                "journal_id": self.company_data["default_journal_misc"].id,
                "date": "2026-06-30",
                "audit_closing_settles": settles,
                "line_ids": [
                    (0, 0, {"account_id": self.linked_account.id, "debit": 300.0, "credit": 0.0}),
                    (0, 0, {"account_id": self.company_data["default_account_payable"].id, "debit": 0.0, "credit": 300.0}),
                ],
            }
        )
        accrual.action_post()
        reversal = accrual._reverse_moves(
            [{"date": "2026-07-01", "audit_closing_settles": settles}]
        )
        reversal.action_post()
        return accrual, reversal

    def test_the_accrual_of_a_bill_to_be_received_is_measured(self):
        self._linked_cost_and_accrual(settles=True)
        run = self.env["account.audit.run"].create(
            {
                "company_ids": [(6, 0, self.company.ids)],
                "date_from": "2026-06-01",
                "date_to": "2026-06-30",
                "check_ids": [(6, 0, self.check.ids)],
            }
        )
        run.action_run()
        # The landed cost and its accrual offset each other at the close.
        self.assertFalse(run.finding_ids)

    def test_a_closing_entry_that_is_not_an_accrual_is_not_measured(self):
        self._linked_cost_and_accrual(settles=False)
        run = self.env["account.audit.run"].create(
            {
                "company_ids": [(6, 0, self.company.ids)],
                "date_from": "2026-06-01",
                "date_to": "2026-06-30",
                "check_ids": [(6, 0, self.check.ids)],
            }
        )
        run.action_run()
        self.assertEqual(run.finding_ids.amount, -300.0)

    def test_the_closing_entry_of_accounting_is_not_measured(self):
        # «Cierre 60/61»: dated on the last day, reversed on the first one.
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        closing = self.env["account.move"].create(
            {
                "move_type": "entry",
                "journal_id": self.company_data["default_journal_misc"].id,
                "date": "2026-06-30",
                "line_ids": [
                    (0, 0, {"account_id": self.variation_account.id, "debit": 0.0, "credit": 5_000.0}),
                    (0, 0, {"account_id": self.company_data["default_account_payable"].id, "debit": 5_000.0, "credit": 0.0}),
                ],
            }
        )
        closing.action_post()
        reversal = closing._reverse_moves([{"date": "2026-07-01"}])
        reversal.action_post()
        run = self._run()
        self.assertEqual(run.finding_ids.amount, 5_000.0)
        self.assertIn("first day", run.finding_ids.what_happened)

    def test_the_close_with_its_reversal_scheduled_is_recognised(self):
        # Audited before the cron posts the reversal of the 1st.
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        closing = self.env["account.move"].create(
            {
                "move_type": "entry",
                "journal_id": self.company_data["default_journal_misc"].id,
                "date": "2026-06-30",
                "line_ids": [
                    (0, 0, {"account_id": self.variation_account.id, "debit": 0.0, "credit": 5_000.0}),
                    (0, 0, {"account_id": self.company_data["default_account_payable"].id, "debit": 5_000.0, "credit": 0.0}),
                ],
            }
        )
        closing.action_post()
        reversal = closing._reverse_moves([{"date": "2026-07-01", "auto_post": "at_date"}])
        self.assertEqual(reversal.state, "draft")
        run = self._run()
        finding = run.finding_ids
        self.assertIn("first day", finding.what_happened)
        # Counted once: the causes add up to the residual.
        self.assertAlmostEqual(sum(finding.line_ids.mapped("amount")), finding.amount)

    def test_an_entry_reversed_the_next_day_mid_month_is_not_a_close(self):
        # The closing entry is recognised only at month end.
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            5_000.0,
        )
        entry = self.env["account.move"].create(
            {
                "move_type": "entry",
                "journal_id": self.company_data["default_journal_misc"].id,
                "date": "2026-06-15",
                "line_ids": [
                    (0, 0, {"account_id": self.variation_account.id, "debit": 0.0, "credit": 5_000.0}),
                    (0, 0, {"account_id": self.company_data["default_account_payable"].id, "debit": 5_000.0, "credit": 0.0}),
                ],
            }
        )
        entry.action_post()
        reversal = entry._reverse_moves([{"date": "2026-06-16"}])
        reversal.action_post()
        run = self._run()
        self.assertNotIn("first day", run.finding_ids.what_happened)

    def test_each_circuit_is_measured_on_its_own(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        raw_purchase = self._account("AUD602", "Raw purchases", "expense")
        raw_variation = self._account("AUD612", "Raw variation", "expense")
        raw_purchase_role = self._role("test_raw_purchase", "Raw purchases")
        raw_variation_role = self._role("test_raw_variation", "Raw variation")
        self._map(raw_purchase_role, raw_purchase)
        self._map(raw_variation_role, raw_variation)
        self.env["stock.audit.circuit"].create(
            {
                "company_id": self.company.id,
                "name": "Raw materials",
                "purchase_role_id": raw_purchase_role.id,
                "variation_role_id": raw_variation_role.id,
            }
        )
        self._post(
            self.purchase_account,
            self.company_data["default_account_payable"],
            1_000.0,
        )
        self._post(
            raw_purchase, self.company_data["default_account_payable"], 9_000.0
        )
        run = self._run()
        self.assertEqual(len(run.finding_ids), 2)
        amounts = sorted(run.finding_ids.mapped("amount"))
        self.assertEqual(amounts, [1_000.0, 9_000.0])

    def test_a_branch_measures_on_its_own_books_with_the_parent_circuit(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        self._circuit()
        branch = self.env["res.company"].create(
            {"name": "Audit branch", "parent_id": self.company.id}
        )
        branch.stock_audit_inventory_mode = "perpetual"
        branch.account_audit_ok = True
        circuits = self.env["stock.audit.circuit"]._for_company(branch)
        self.assertEqual(circuits.company_id, self.company)
        run = self._run(companies=self.company | branch)
        self.assertNotEqual(
            self._coverage(run, branch).status, "not_evaluable"
        )

    def test_a_branch_auditor_without_the_parent_reads_its_circuits(self):
        self._circuit()
        branch = self.env["res.company"].create(
            {"name": "Audit branch only", "parent_id": self.company.id}
        )
        user = self.env["res.users"].create(
            {
                "name": "Branch stock manager",
                "login": "audit_branch_only",
                "company_id": branch.id,
                "company_ids": [(6, 0, branch.ids)],
                "group_ids": [(6, 0, self.env.ref("stock.group_stock_manager").ids)],
            }
        )
        circuits = (
            self.env["stock.audit.circuit"]
            .with_user(user)
            .with_context(allowed_company_ids=branch.ids)
            ._for_company(branch)
        )
        self.assertEqual(circuits.company_id, self.company)
        self.assertEqual(circuits.name, "Merchandise")

    def test_the_missing_roles_are_named_as_the_user_reads_them(self):
        self.company.stock_audit_inventory_mode = "perpetual"
        circuit = self._circuit()
        circuit.purchase_role_id = self._role("test_unmapped", "Unmapped")
        run = self._run()
        coverage = self._coverage(run)
        self.assertEqual(coverage.status, "not_evaluable")
        self.assertIn("Purchases", coverage.reason)
        self.assertNotIn(" purchase", coverage.reason)

    def test_a_company_that_only_moves_consumables_does_not_apply(self):
        self.company.stock_audit_inventory_mode = False
        product = self.env["product.product"].create(
            {"name": "Office paper", "type": "consu", "is_storable": False}
        )
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.company.id)], limit=1
        )
        move = self.env["stock.move"].create(
            {
                "product_id": product.id,
                "product_uom_qty": 1.0,
                "product_uom": product.uom_id.id,
                "location_id": warehouse.lot_stock_id.id,
                "location_dest_id": self.env.ref("stock.stock_location_customers").id,
            }
        )
        move._action_confirm()
        move.quantity = 1.0
        move.picked = True
        move._action_done()
        self.assertEqual(move.state, "done")
        run = self._run()
        self.assertEqual(self._coverage(run).status, "not_applicable")

    def test_the_two_legs_of_a_circuit_cannot_be_the_same_role(self):
        with self.assertRaises(ValidationError):
            self.env["stock.audit.circuit"].create(
                {
                    "company_id": self.company.id,
                    "name": "Broken",
                    "purchase_role_id": self.purchase_role.id,
                    "variation_role_id": self.purchase_role.id,
                }
            )
