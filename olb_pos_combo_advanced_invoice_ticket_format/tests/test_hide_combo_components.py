from lxml import html

from odoo import Command
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.common import TestPoSCommon

TICKET = "olb_invoice_ticket_format.action_report_invoice_ticket_format"


@tagged("post_install", "-at_install")
class TestHideComboComponents(TestPoSCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.config = cls.basic_config
        cls.config.sell_based_on_combo_price = True
        cls.vanilla = cls.create_product("Vanilla base", cls.categ_basic, 0.0)
        cls.drizzle = cls.create_product("Drizzle", cls.categ_basic, 2.0)
        combo = cls.env["product.combo"].create({
            "name": "Ice cream",
            "company_id": cls.company.id,
            "combo_item_ids": [
                Command.create({"product_id": cls.vanilla.id}),
                Command.create({"product_id": cls.drizzle.id, "extra_price": 2.0, "keep_extra_price": True}),
            ],
        })
        cls.ice_cream = cls.env["product.product"].create({
            "name": "Artisan ice cream",
            "type": "combo",
            "list_price": 18.0,
            "taxes_id": False,
            "available_in_pos": True,
            "combo_ids": [Command.link(combo.id)],
            "company_id": cls.company.id,
        })

    def _invoice(self):
        session = self.open_new_session()

        def line(product, price, **values):
            return Command.create({
                "product_id": product.id, "qty": 1, "price_unit": price,
                "price_subtotal": price, "price_subtotal_incl": price, "tax_ids": [], **values,
            })

        order = self.env["pos.order"].create({
            "session_id": session.id,
            "partner_id": self.customer.id,
            "lines": [line(self.ice_cream, 18.0)],
            "amount_tax": 0.0, "amount_total": 20.0, "amount_paid": 0.0, "amount_return": 0.0,
        })
        parent = order.lines
        order.write({"lines": [
            line(self.vanilla, 0.0, combo_parent_id=parent.id),
            line(self.drizzle, 2.0, combo_parent_id=parent.id),
        ]})
        self.env["pos.make.payment"].with_context(active_id=order.id).create({"amount": 20.0}).check()
        order.with_context(generate_pdf=False).action_pos_order_invoice()
        return order.account_move

    def _ticket_products(self, invoice):
        content = self.env["ir.actions.report"]._render_qweb_html(TICKET, invoice.ids)[0]
        return html.fromstring(content).text_content()

    def test_the_included_choices_are_left_out(self):
        self.config.hide_combo_components_invoice = True
        invoice = self._invoice()
        ticket = self._ticket_products(invoice)
        self.assertIn("Artisan ice cream", ticket)
        self.assertIn("Drizzle", ticket, "a charged choice is billed, so it is printed")
        self.assertNotIn("Vanilla base", ticket)
        self.assertIn(self.vanilla, invoice.invoice_line_ids.product_id, "only the paper changes")

    def test_without_the_option_every_choice_is_printed(self):
        ticket = self._ticket_products(self._invoice())
        self.assertIn("Vanilla base", ticket)
        self.assertIn("Drizzle", ticket)
