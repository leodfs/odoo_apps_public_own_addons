from datetime import datetime

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestKardexBridge(TransactionCase):

    def test_valuation_history_opens_the_layers_of_the_product(self):
        category = self.env["product.category"].create({
            "name": "Average", "property_cost_method": "average", "property_valuation": "real_time",
        })
        product = self.env["product.product"].create({
            "name": "Hammer", "is_storable": True, "categ_id": category.id, "standard_price": 10.0,
        })
        stock = self.env.ref("stock.stock_location_stock")
        supplier = self.env.ref("stock.stock_location_suppliers")
        move = self.env["stock.move"].create({
            "product_id": product.id, "product_uom_qty": 5.0, "price_unit": 12.0,
            "location_id": supplier.id, "location_dest_id": stock.id,
        })
        move._action_confirm()
        move._action_assign()
        move.picked = True
        move._action_done()
        action = product.product_tmpl_id.action_open_valuation_cost_history()
        layers = self.env[action["res_model"]].search(action["domain"])
        self.assertTrue(layers)
        self.assertEqual(layers.product_id, product)
        self.assertEqual(action["views"][0][1], "list")
        self.assertEqual(product.action_open_valuation_cost_history()["domain"], action["domain"])

    def test_valuation_cost_changes_are_the_ones_of_odoo(self):
        product = self.env["product.product"].create({"name": "Chisel", "standard_price": 10.0})
        product.standard_price = 14.0
        action = product.product_tmpl_id.action_open_valuation_cost_changes()
        values = self.env[action["res_model"]].search(action["domain"])
        self.assertEqual(values.product_id, product)
        self.assertIn(14.0, values.mapped("value"))
        self.assertEqual(product.action_open_valuation_cost_changes()["domain"], action["domain"])

    def test_valuation_cost_changes_leave_out_the_opening_value(self):
        # Odoo records the cost a product is created with as a value dated on
        # the first possible day (shown as an invalid date): not a change.
        product = self.env["product.product"].create({"name": "Mallet", "standard_price": 10.0})
        product.standard_price = 14.0
        action = product.product_tmpl_id.action_open_valuation_cost_changes()
        values = self.env[action["res_model"]].search(action["domain"])
        self.assertEqual(values.mapped("value"), [14.0])
        self.assertNotIn(datetime.min, values.mapped("date"))
