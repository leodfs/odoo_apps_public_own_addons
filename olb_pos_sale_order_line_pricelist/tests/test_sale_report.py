from odoo import Command
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.common import TestPoSCommon


@tagged("post_install", "-at_install")
class TestSaleReportLinePricelist(TestPoSCommon):

    def setUp(self):
        super().setUp()
        self.config = self.basic_config
        currency = self.config.currency_id
        self.dealer = self.env["product.pricelist"].create({"name": "Dealer", "currency_id": currency.id})
        self.config.write({
            "use_pricelist": True,
            "available_pricelist_ids": [Command.link(self.dealer.id)],
            "line_pricelist": True,
        })
        self.product = self.create_product("Report Hammer", self.categ_basic, 100.0)

    def test_register_lines_appear_with_their_pricelist(self):
        self.open_new_session()
        order_data = self.create_ui_order_data([
            {"product": self.product, "quantity": 1, "line_pricelist_id": self.dealer.id},
        ])
        self.env["pos.order"].sync_from_ui([order_data])
        self.env.flush_all()
        rows = self.env["sale.report"].sudo().search_read(
            [("product_id", "=", self.product.id)], ["line_pricelist_id", "order_reference"]
        )
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["line_pricelist_id"][0], self.dealer.id)
        self.assertTrue(rows[0]["order_reference"].startswith("pos.order,"))

    def test_a_sales_order_paid_at_the_register_keeps_its_line_pricelists(self):
        # Even where only managers choose the pricelist of a line, and with a
        # pricelist the register does not offer: it was chosen in Sales.
        self.config.line_pricelist_manager_only = True
        wholesale = self.env["product.pricelist"].create({
            "name": "Sales only", "currency_id": self.config.currency_id.id,
        })
        sale_order = self.env["sale.order"].sudo().create({
            "partner_id": self.customer.id,
            "pricelist_id": self.config.pricelist_id.id,
            "order_line": [
                Command.create({"product_id": self.product.id, "line_pricelist_id": wholesale.id}),
                Command.create({"product_id": self.product.id}),
            ],
        })
        own_line, plain_line = sale_order.order_line
        self.open_new_session()
        order_data = self.create_ui_order_data([
            {"product": self.product, "quantity": 1, "sale_order_line_id": own_line.id,
             "sale_order_origin_id": sale_order.id},
            {"product": self.product, "quantity": 1, "sale_order_line_id": plain_line.id,
             "sale_order_origin_id": sale_order.id},
        ])
        self.env["pos.order"].sync_from_ui([order_data])
        pos_lines = self.env["pos.order.line"].search([("sale_order_line_id", "in", sale_order.order_line.ids)])
        by_sale_line = {line.sale_order_line_id: line for line in pos_lines}
        self.assertEqual(by_sale_line[own_line].line_pricelist_id, wholesale)
        self.assertFalse(by_sale_line[plain_line].line_pricelist_id)
