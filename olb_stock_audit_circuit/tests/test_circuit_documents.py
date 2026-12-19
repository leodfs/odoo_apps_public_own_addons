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
        cls.stock_account.account_stock_variation_id = cls.variation_account
        cls.category = cls.env["product.category"].create({
            "name": "Merchandise",
            "property_valuation": "real_time",
            "property_cost_method": "average",
            "property_stock_valuation_account_id": cls.stock_account.id,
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
                "price_unit": 10.0, "tax_ids": [(6, 0, [])]})],
        })
        order.button_confirm()
        return order

    def _receive(self, order):
        picking = order.picking_ids.filtered(lambda p: p.state not in ("done", "cancel"))
        for move in picking.move_ids:
            move.quantity = move.product_uom_qty
            move.picked = True
        picking.button_validate()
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
        # In 19 the receipt posts nothing: the residue of ST-01 is not moved.
        self.assertFalse(self._residue(run))
        # 7) the closing adjustment, as the bill would book it: Debit
        # purchases / Credit bills to be received (by supplier) and Debit
        # stock / Credit change in stock, reversed on the first day.
        lines = json.loads(finding.closing_lines)
        self.assertEqual(
            sorted((l["account_id"], l["debit"], l["credit"], l["partner_id"]) for l in lines),
            sorted([
                (self.purchase_account.id, 100.0, 0.0, False),
                (self.unbilled_account.id, 0.0, 100.0, self.partner_a.commercial_partner_id.id),
                (self.stock_account.id, 100.0, 0.0, False),
                (self.variation_account.id, 0.0, 100.0, False),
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
        # In 19 the bill booked the stock: it moves to stock to be received.
        self.assertEqual(pairs, sorted([
            (self.transit_account.id, 100.0, 0.0), (self.stock_account.id, 0.0, 100.0)]))

    def test_a_partial_receipt_is_the_missing_part(self):
        order = self._order(self._product(), quantity=10.0)
        picking = order.picking_ids
        picking.move_ids.quantity = 4.0
        picking.move_ids.picked = True
        picking.with_context(cancel_backorder=True)._action_done()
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
        # In 19 the bill of a dropship goes to the expense: there is no
        # stock to receive nor to present at the close.
        self.assertFalse(self._group(run, "unbilled"))

    # ------------------------------------------------------------------
    # 3, 9) the stock entries that hit the purchases
    # ------------------------------------------------------------------

    def _count_into_the_purchases(self, quantity=5.0):
        # In 19 only the moves through a location with its own account post:
        # a count whose inventory location was given the purchase account.
        product = self._product()
        location = self.env["stock.location"].search([
            ("usage", "=", "inventory"), ("company_id", "=", self.company.id)], limit=1)
        location.valuation_account_id = self.purchase_account
        warehouse = self.env["stock.warehouse"].search(
            [("company_id", "=", self.company.id)], limit=1)
        self.env["stock.quant"].with_context(inventory_mode=True).create({
            "product_id": product.id, "location_id": warehouse.lot_stock_id.id,
            "inventory_quantity": quantity,
        }).with_context(force_period_date="2026-10-20").action_apply_inventory()
        return product

    def test_stock_entries_that_hit_the_purchases(self):
        self._count_into_the_purchases()
        run = self._run_documents()
        finding = self._group(run, "stock_purchase")
        self.assertAlmostEqual(finding.amount, -50.0, places=2)
        self.assertIn("Merchandise", finding.line_ids.label)
        self.assertIn("AUD601", finding.line_ids.label)
        self.assertIn("stock moves: AUD601 is the expense account of the category",
                      finding.line_ids.label)
        self.assertTrue(finding.process_key)
        # The residue of ST-01 is explained by this group.
        self.assertIn("-50.00 of stock entries in the purchases",
                      self._residue(run).what_happened.replace("\xa0", " "))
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
            {(self.purchase_account, 50.0, 0.0), (self.variation_account, 0.0, 50.0)})
        self.assertEqual(finding.state, "corrected")
        again = executor._audit_process_stock_circuit_reclassify(finding)
        self.assertFalse(again.get("created"))
        move.action_post()
        run = self._run_documents()
        self.assertFalse(self._group(run, "stock_purchase"))
        self.assertFalse(self._group(run, "manual"))
        self.assertEqual(finding.state, "corrected")
        # What hits the purchases after the correction is a new finding.
        self._count_into_the_purchases(2.0)
        new = self._group(self._run_documents(), "stock_purchase")
        self.assertNotEqual(new, finding)
        self.assertAlmostEqual(new.amount, -20.0, places=2)
        self.assertEqual(new.state, "open")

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
        self.assertIn("By document (ST-10): $ -7.00 = $ -7.00 of entries by hand; "
                      "not explained: $ 0.00.", text)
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

    def test_the_inventory_closing_of_odoo_is_not_an_entry_by_hand(self):
        # The closing of the valuation report books the stock of the receipt
        # against the change in stock: the adjustment only lacks the
        # purchase against the bills to be received, and the reconciliation
        # still adds up to the cent.
        order = self._order(self._product())
        self._receive(order)
        self.company.account_stock_journal_id = self.journal
        self.company.account_stock_valuation_id = self.stock_account
        self.company.action_close_stock_valuation(at_date="2026-10-31", auto_post=True)
        closing = self.env["account.move"].search([
            ("journal_id", "=", self.journal.id), ("date", "=", "2026-10-31"),
            ("line_ids.account_id", "=", self.stock_account.id)])
        self.assertTrue(closing)
        run = self._run_documents()
        self.assertFalse(self._group(run, "manual"))
        finding = self._group(run, "unbilled")
        lines = json.loads(finding.closing_lines)
        self.assertEqual(
            sorted((l["account_id"], l["debit"], l["credit"]) for l in lines),
            sorted([(self.purchase_account.id, 100.0, 0.0),
                    (self.unbilled_account.id, 0.0, 100.0)]))
        residue = self._residue(run)
        self.assertAlmostEqual(residue.amount, -100.0, places=2)
        text = residue.what_happened.replace("\xa0", " ")
        # Each piece is a line of the breakdown: the closing is not counted
        # twice, nor does a receipts-against-bills piece appear from nowhere.
        self.assertIn("By document (ST-10): $ -100.00 = $ -100.00 of received and "
                      "not billed; not explained: $ 0.00.", text)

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

