import json
import unittest

from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.tests import tagged
from odoo.tools import mute_logger

from . import test_audit_circuit

Base = test_audit_circuit.TestAuditCircuit


@tagged("post_install", "-at_install")
class TestCircuitDocuments(AccountTestInvoicingCommon):
    """The residue of the circuit taken down to its documents (ST-10),
    with the closing adjustments and the reclassification it proposes."""

    _role = classmethod(Base._role.__func__)
    _account = classmethod(Base._account.__func__)
    _map = classmethod(Base._map.__func__)
    _post = Base._post

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The texts and amounts asserted below are the English ones: a database installed in
        # another language must not change them.
        cls.env["res.lang"]._activate_lang("en_US")
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        if "purchase.order" not in cls.env:
            raise unittest.SkipTest("purchase is not installed")
        with mute_logger("odoo.addons.olb_stock_valuation_edit_lock.models.ir_config_parameter"):
            cls.env["ir.config_parameter"].sudo().set_param(
                "olb_stock.valuation_edit_lock_disabled", "True")
        cls.check = cls.env.ref("olb_stock_audit_circuit.check_inventory_circuit_residue")
        cls.company.account_audit_ok = True
        cls.journal = cls.company_data["default_journal_misc"]
        cls.purchase_role = cls._role("test_purchase", "Purchases")
        cls.variation_role = cls._role("test_variation", "Change in stock")
        cls.linked_role = cls._role("test_linked", "Linked costs")
        cls.purchase_account = cls._account("AUD601", "Purchases", "expense")
        cls.variation_account = cls._account("AUD611", "Change in stock", "expense")
        cls.linked_account = cls._account("AUD609", "Linked costs", "expense")
        cls._map(cls.purchase_role, cls.purchase_account)
        cls._map(cls.variation_role, cls.variation_account)
        cls._map(cls.linked_role, cls.linked_account)
        cls.company.stock_audit_inventory_mode = "perpetual"
        cls.company.account_audit_journal_id = cls.journal
        cls.documents = cls.env.ref(
            "olb_stock_audit_circuit.check_inventory_circuit_documents"
        )
        cls.stock_account = cls._account("AUD201", "Stock", "asset_current")
        cls.transit_account = cls._account("AUD281", "Stock to be received", "asset_current")
        cls.unbilled_account = cls.env["account.account"].create({
            "name": "Bills to be received", "code": "AUD4211",
            "account_type": "liability_payable", "reconcile": True,
            "company_ids": [(6, 0, cls.company.ids)],
        })
        cls._map(cls.env.ref("olb_stock_audit_circuit.role_goods_in_transit"), cls.transit_account)
        cls._map(cls.env.ref("olb_stock_audit_circuit.role_unbilled_payables"), cls.unbilled_account)
        cls.category = cls.env["product.category"].create({
            "name": "Merchandise",
            "property_valuation": "real_time",
            "property_cost_method": "average",
            "property_stock_valuation_account_id": cls.stock_account.id,
            "property_stock_account_input_categ_id": cls.variation_account.id,
            "property_stock_account_output_categ_id": cls.variation_account.id,
            "property_account_expense_categ_id": cls.purchase_account.id,
        })
        cls.circuit = cls.env["stock.audit.circuit"].create({
            "company_id": cls.company.id,
            "name": "Merchandise",
            "purchase_role_id": cls.purchase_role.id,
            "variation_role_id": cls.variation_role.id,
            "linked_cost_role_id": cls.linked_role.id,
        })

    # ------------------------------------------------------------------
    # documents
    # ------------------------------------------------------------------

    def _product(self, category=None):
        return self.env["product.product"].create({
            "name": "Crown", "is_storable": True, "standard_price": 10.0,
            "categ_id": (category or self.category).id,
            "purchase_method": "purchase", "supplier_taxes_id": [(6, 0, [])],
        })

    def _order(self, product, quantity=10.0):
        order = self.env["purchase.order"].create({
            "partner_id": self.partner_a.id,
            "order_line": [(0, 0, {
                "product_id": product.id, "product_qty": quantity,
                "price_unit": 10.0, "taxes_id": [(6, 0, [])]})],
        })
        order.button_confirm()
        return order

    def _receive(self, order):
        picking = order.picking_ids.filtered(lambda p: p.state not in ("done", "cancel"))
        for move in picking.move_ids:
            move.quantity = move.product_uom_qty
            move.picked = True
        picking.with_context(force_period_date="2026-10-10").button_validate()
        picking.move_ids.write({"date": "2026-10-10 15:00:00"})
        return picking

    def _bill(self, order, quantity=None):
        bill = self.env["account.move"].create({
            "move_type": "in_invoice",
            "partner_id": order.partner_id.id,
            "invoice_date": "2026-10-12",
            "date": "2026-10-12",
            "invoice_line_ids": [(0, 0, {
                "product_id": line.product_id.id,
                "quantity": quantity or line.product_qty,
                "price_unit": line.price_unit,
                "purchase_line_id": line.id,
                # As some companies have it: the bill goes to the purchases.
                "account_id": self.purchase_account.id,
                "tax_ids": [(6, 0, [])],
            }) for line in order.order_line],
        })
        bill.action_post()
        return bill

    def _run_documents(self, date_to="2026-10-31"):
        run = self.env["account.audit.run"].create({
            "company_ids": [(6, 0, self.company.ids)],
            "date_from": "2026-10-01",
            "date_to": date_to,
            "check_ids": [(6, 0, (self.documents | self.check).ids)],
        })
        run.action_run()
        return run

    def _group(self, run, key):
        return run.finding_ids.filtered(
            lambda f: f.check_id == self.documents
            and (f.finding_key or "").split("#")[0].endswith("_" + key)
        )

    def _residue(self, run):
        return run.finding_ids.filtered(lambda f: f.check_id == self.check)

    # ------------------------------------------------------------------
    # 1, 7) received and not billed
    # ------------------------------------------------------------------

    def test_a_receipt_without_its_bill(self):
        order = self._order(self._product())
        self._receive(order)
        run = self._run_documents()
        finding = self._group(run, "unbilled")
        self.assertAlmostEqual(finding.amount, -100.0, places=2)
        self.assertEqual(finding.line_ids.res_model, "purchase.order")
        self.assertEqual(finding.line_ids.res_id, order.id)
        self.assertIn("received 10, billed 0", finding.line_ids.label)
        self.assertEqual(finding.line_ids.partner_id, self.partner_a.commercial_partner_id)
        # The residue of ST-01 does not change and says how it splits.
        residue = self._residue(run)
        self.assertAlmostEqual(residue.amount, -100.0, places=2)
        self.assertIn("-100.00 of received and not billed",
                      residue.what_happened.replace("\xa0", " "))
        # 7) the closing adjustment: Debit purchases / Credit bills to be
        # received, by supplier, reversed on the first day.
        lines = json.loads(finding.closing_lines)
        self.assertEqual(
            sorted((l["account_id"], l["debit"], l["credit"], l["partner_id"]) for l in lines),
            sorted([
                (self.purchase_account.id, 100.0, 0.0, False),
                (self.unbilled_account.id, 0.0, 100.0, self.partner_a.commercial_partner_id.id),
            ]))
        wizard = self.env["account.audit.closing.wizard"].create({"finding_id": finding.id})
        self.assertEqual(str(wizard.date), "2026-10-31")
        self.assertEqual(str(wizard.reversal_date), "2026-11-01")
        wizard.action_create()
        self.assertEqual(finding.closing_move_id.state, "draft")
        self.assertEqual(str(finding.closing_reversal_id.date), "2026-11-01")
        # 10) deleting the adjustment frees the finding for a new one.
        finding.closing_move_id.unlink()
        self.assertFalse(finding.closing_move_id)
        self.assertFalse(finding.closing_reversal_id.exists() and finding.closing_reversal_id)
        self.assertTrue(finding.can_close_adjust)

    def test_a_receipt_billed_later_is_no_gap(self):
        order = self._order(self._product())
        self._receive(order)
        self._bill(order)
        run = self._run_documents()
        self.assertFalse(self._group(run, "unbilled"))
        self.assertFalse(self._group(run, "unreceived"))

    # ------------------------------------------------------------------
    # 2, 8) billed and not received
    # ------------------------------------------------------------------

    def test_a_bill_without_its_receipt(self):
        order = self._order(self._product())
        self._bill(order)
        run = self._run_documents()
        finding = self._group(run, "unreceived")
        self.assertAlmostEqual(finding.amount, 100.0, places=2)
        self.assertIn("received 0, billed 10", finding.line_ids.label)
        lines = json.loads(finding.closing_lines)
        pairs = sorted((l["account_id"], l["debit"], l["credit"]) for l in lines)
        self.assertEqual(pairs, sorted([
            (self.transit_account.id, 100.0, 0.0), (self.variation_account.id, 0.0, 100.0)]))

    def test_a_partial_receipt_is_the_missing_part(self):
        order = self._order(self._product(), quantity=10.0)
        picking = order.picking_ids
        picking.move_ids.quantity = 4.0
        picking.move_ids.picked = True
        picking.with_context(cancel_backorder=True, force_period_date="2026-10-10")._action_done()
        picking.move_ids.write({"date": "2026-10-10 15:00:00"})
        self._bill(order)
        run = self._run_documents()
        finding = self._group(run, "unreceived")
        self.assertAlmostEqual(finding.amount, 60.0, places=2)
        self.assertEqual(finding.line_ids.quantity, 6.0)

    def test_a_dropship_billed_in_part_is_never_goods_to_receive(self):
        # Delivered straight from the supplier to the customer, then billed
        # in part: the goods were never to be received in the warehouse.
        order = self._order(self._product(), quantity=10.0)
        customers = self.env.ref("stock.stock_location_customers")
        picking = order.picking_ids
        picking.location_dest_id = customers
        picking.move_ids.location_dest_id = customers
        self._receive(order)
        self.assertTrue(picking.move_ids._is_dropshipped())
        self._bill(order, quantity=5.0)
        run = self._run_documents()
        self.assertFalse(self._group(run, "unreceived"))
        # In 18 the dropship credits the stock input as a receipt does: what
        # is left is the half still to bill.
        finding = self._group(run, "unbilled")
        self.assertAlmostEqual(finding.amount, -50.0, places=2)
        self.assertEqual(finding.line_ids.quantity, 5.0)

    # ------------------------------------------------------------------
    # 3, 9) the stock entries that hit the purchases
    # ------------------------------------------------------------------

    def _wrong_category(self):
        return self.env["product.category"].create({
            "name": "Wrongly set",
            "property_valuation": "real_time",
            "property_cost_method": "average",
            "property_stock_valuation_account_id": self.stock_account.id,
            "property_stock_account_input_categ_id": self.purchase_account.id,
            "property_stock_account_output_categ_id": self.purchase_account.id,
            "property_account_expense_categ_id": self.purchase_account.id,
        })

    def test_a_category_that_sends_the_stock_to_the_purchases(self):
        order = self._order(self._product(self._wrong_category()))
        self._receive(order)
        run = self._run_documents()
        finding = self._group(run, "stock_purchase")
        self.assertAlmostEqual(finding.amount, -100.0, places=2)
        self.assertIn("Wrongly set", finding.line_ids.label)
        self.assertIn("AUD601", finding.line_ids.label)
        self.assertIn("stock moves: AUD601 is the stock input account of the category",
                      finding.line_ids.label)
        self.assertEqual(finding.line_ids.res_model, "product.category")
        self.assertTrue(finding.process_key)
        # 9) the reclassification, without reversal.
        executor = self.env["account.audit.executor"]
        result = executor._audit_process_stock_circuit_reclassify(finding)
        move = result["created"]
        self.assertEqual(move.state, "draft")
        self.assertEqual(move.audit_finding_id, finding)
        self.assertFalse(move.audit_closing_adjustment)
        self.assertFalse(self.env["account.move"].search([("reversed_entry_id", "=", move.id)]))
        self.assertEqual(
            {(l.account_id, l.debit, l.credit) for l in move.line_ids},
            {(self.purchase_account, 100.0, 0.0), (self.variation_account, 0.0, 100.0)})
        self.assertEqual(finding.state, "corrected")
        self.assertFalse(executor._audit_process_stock_circuit_reclassify(finding).get("created"))
        move.action_post()
        run = self._run_documents()
        self.assertFalse(self._group(run, "stock_purchase"))
        self.assertFalse(self._group(run, "manual"))
        self.assertEqual(finding.state, "corrected")

    def test_a_return_to_the_supplier_with_the_wrong_category(self):
        order = self._order(self._product(self._wrong_category()))
        picking = self._receive(order)
        wizard = self.env["stock.return.picking"].with_context(
            active_id=picking.id, active_model="stock.picking").create({})
        for line in wizard.product_return_moves:
            line.quantity = 3.0
        action = wizard.action_create_returns()
        back = self.env["stock.picking"].browse(action["res_id"])
        for move in back.move_ids:
            move.quantity = 3.0
            move.picked = True
        back.with_context(force_period_date="2026-10-11").button_validate()
        run = self._run_documents()
        finding = self._group(run, "stock_purchase")
        self.assertAlmostEqual(finding.amount, -70.0, places=2)
        self.assertIn("Wrongly set", finding.line_ids.label)
        # Its receipt already counts in group 1: it is not also a gap of the
        # order line, or the reconciliation would count it twice.
        self.assertFalse(self._group(run, "unbilled"))

    # ------------------------------------------------------------------
    # 4) entries by hand
    # ------------------------------------------------------------------

    def test_an_entry_by_hand_on_the_change_in_stock(self):
        move = self.env["account.move"].create({
            "move_type": "entry", "journal_id": self.journal.id,
            "date": "2026-10-15", "ref": "Ajuste a mano",
            "line_ids": [
                (0, 0, {"account_id": self.stock_account.id, "debit": 50.0}),
                (0, 0, {"account_id": self.variation_account.id, "credit": 50.0}),
            ],
        })
        move.action_post()
        run = self._run_documents()
        finding = self._group(run, "manual")
        self.assertAlmostEqual(finding.amount, -50.0, places=2)
        self.assertIn("Ajuste a mano", finding.line_ids.label)
        self.assertEqual(finding.line_ids.res_id, move.id)
        self.assertFalse(finding.closing_lines)
        self.assertFalse(finding.can_prepare_entry)

    # ------------------------------------------------------------------
    # 5) a balanced circuit, and the reconciliation to the cent
    # ------------------------------------------------------------------

    def test_a_balanced_circuit_has_no_documents(self):
        order = self._order(self._product())
        self._receive(order)
        self._bill(order)
        run = self._run_documents()
        self.assertFalse(run.finding_ids.filtered(lambda f: f.check_id == self.documents))
        coverage = run.coverage_ids.filtered(lambda c: c.check_id == self.documents)
        self.assertEqual(coverage.status, "clean")

    def test_the_groups_and_the_rest_add_up_to_the_residue(self):
        unbilled = self._order(self._product())
        self._receive(unbilled)
        unreceived = self._order(self._product())
        self._bill(unreceived)
        self._post(self.stock_account, self.variation_account, 7.0)
        run = self._run_documents()
        residue = self._residue(run).amount
        self.assertAlmostEqual(residue, -7.0, places=2)
        self.assertAlmostEqual(self._group(run, "manual").amount, -7.0, places=2)
        self.assertAlmostEqual(self._group(run, "unbilled").amount, -100.0, places=2)
        self.assertAlmostEqual(self._group(run, "unreceived").amount, 100.0, places=2)
        text = self._residue(run).what_happened.replace("\xa0", " ")
        self.assertIn("By document (ST-10): $ -7.00 = $ -100.00 of received and not "
                      "billed + $ 100.00 of billed and not received + $ -7.00 of "
                      "entries by hand; not explained: $ 0.00.", text)
        # ST-10 does not add to the residue of the run.
        self.assertFalse(self.documents.affects_aggregate)
        self.assertAlmostEqual(run.residue, residue, places=2)

    def test_a_periodic_company_does_not_apply(self):
        self.company.stock_audit_inventory_mode = "periodic"
        run = self._run_documents()
        coverage = run.coverage_ids.filtered(lambda c: c.check_id == self.documents)
        self.assertEqual(coverage.status, "not_applicable")

    def test_without_the_role_the_adjustment_says_what_is_missing(self):
        self.env["account.audit.role.map"].search([
            ("role_id", "=", self.env.ref("olb_stock_audit_circuit.role_unbilled_payables").id),
        ]).unlink()
        order = self._order(self._product())
        self._receive(order)
        finding = self._group(self._run_documents(), "unbilled")
        self.assertFalse(finding.closing_lines)
        self.assertIn("Bills to be received", finding.verdict_note)

    # ------------------------------------------------------------------
    # revisión independiente
    # ------------------------------------------------------------------

    def test_the_landed_cost_is_not_owed_to_the_supplier_of_the_goods(self):
        if "stock.landed.cost" not in self.env:
            self.skipTest("landed costs are not installed")
        order = self._order(self._product())
        picking = self._receive(order)
        freight = self.env["product.product"].create({
            "name": "Freight", "type": "service", "landed_cost_ok": True})
        cost = self.env["stock.landed.cost"].create({
            "date": "2026-10-15", "picking_ids": [(6, 0, picking.ids)],
            "cost_lines": [(0, 0, {
                "product_id": freight.id, "name": "Freight", "price_unit": 30.0,
                "split_method": "equal", "account_id": self.linked_account.id})],
        })
        cost.button_validate()
        finding = self._group(self._run_documents(), "unbilled")
        self.assertAlmostEqual(finding.amount, -100.0, places=2)

    def test_a_change_of_value_by_hand_is_told_apart(self):
        product = self._product()
        order = self._order(product)
        self._receive(order)
        self._bill(order)
        wizard = self.env["stock.valuation.layer.revaluation"].create({
            "product_id": product.id, "added_value": 20.0,
            "account_id": self.purchase_account.id, "date": "2026-10-20",
        })
        wizard.action_validate_revaluation()
        run = self._run_documents()
        finding = self._group(run, "stock_purchase")
        self.assertAlmostEqual(finding.amount, -20.0, places=2)
        self.assertIn("changes of value: AUD601", finding.line_ids.label)
        text = self._residue(run).what_happened.replace("\xa0", " ")
        self.assertIn("-20.00 of stock entries in the purchases", text)
        self.assertIn("not explained: $ 0.00.", text)

