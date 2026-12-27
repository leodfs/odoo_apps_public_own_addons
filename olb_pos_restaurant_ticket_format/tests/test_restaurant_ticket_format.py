from lxml import html

from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.common import TestPoSCommon

TICKET = "olb_invoice_ticket_format.action_report_invoice_ticket_format"


@tagged("post_install", "-at_install")
class TestRestaurantTicketFormat(TestPoSCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.config = cls.basic_config
        cls.config.module_pos_restaurant = True
        floor = cls.env["restaurant.floor"].create({
            "name": "Terrace",
            "pos_config_ids": [(4, cls.config.id)],
        })
        cls.table = cls.env["restaurant.table"].create({
            "floor_id": floor.id,
            "table_number": 12,
            "seats": 4,
        })
        cls.pizza = cls.create_product("Pizza", cls.categ_basic, 110.0)

    def _invoiced_order(self, **order_values):
        self.open_new_session()
        order_data = self.create_ui_order_data(
            [(self.pizza, 1)],
            customer=self.customer,
            is_invoiced=True,
            payments=[(self.cash_pm1, 110.0)],
            pos_order_ui_args=order_values,
        )
        result = self.env["pos.order"].sync_from_ui([order_data])
        return self.env["pos.order"].browse(result["pos.order"][0]["id"])

    def _ticket_lines(self, order):
        content = self.env["ir.actions.report"]._render_qweb_html(
            TICKET, order.account_move.ids)[0]
        ticket = html.fromstring(content)
        return {
            css_class: " ".join(" ".join(node.text_content().split())
                                for node in ticket.find_class(css_class))
            for css_class in (
                "invoice-ticket__pos-customer-count",
                "invoice-ticket__pos-floor-name",
                "invoice-ticket__pos-table-name",
            )
        }

    def test_order_at_a_table(self):
        order = self._invoiced_order(table_id=self.table.id, customer_count=3)
        self.assertEqual(self._ticket_lines(order), {
            "invoice-ticket__pos-customer-count": "Number of guests:3",
            "invoice-ticket__pos-floor-name": "Floor:Terrace",
            "invoice-ticket__pos-table-name": "Table:12",
        })

    def test_direct_sale_only_shows_the_guests(self):
        order = self._invoiced_order(customer_count=2)
        self.assertEqual(self._ticket_lines(order), {
            "invoice-ticket__pos-customer-count": "Number of guests:2",
            "invoice-ticket__pos-floor-name": "",
            "invoice-ticket__pos-table-name": "",
        })

    def test_invoice_without_order_is_unchanged(self):
        invoice = self.env["account.move"].create({
            "move_type": "out_invoice",
            "partner_id": self.customer.id,
            "invoice_line_ids": [(0, 0, {"name": "Service", "price_unit": 10.0})],
        })
        content = self.env["ir.actions.report"]._render_qweb_html(
            TICKET, invoice.ids)[0].decode()
        self.assertNotIn("invoice-ticket__pos-customer-count", content)
        self.assertNotIn("invoice-ticket__pos-table-name", content)
