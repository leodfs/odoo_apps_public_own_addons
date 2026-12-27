from odoo import Command
from odoo.tests import tagged

from odoo.addons.pos_hr.tests.test_frontend import TestPosHrHttpCommon


@tagged("post_install", "-at_install")
class TestLinePricelistEmployeeAccess(TestPosHrHttpCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # English messages and amounts, whatever languages the database has.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        cls.env["res.lang"]._activate_lang("en_US")
        (cls.pos_user | cls.pos_admin).lang = "en_US"
        cls.env.ref("base.group_user").implied_ids |= cls.env.ref("product.group_product_pricelist")
        cls.hammer = cls.env["product.product"].create({
            "name": "LPA Hammer", "list_price": 100.0, "available_in_pos": True, "taxes_id": False,
        })
        currency = cls.main_pos_config.currency_id
        cls.retail = cls.env["product.pricelist"].create({"name": "LPA Retail", "currency_id": currency.id})
        cls.dealer = cls.env["product.pricelist"].create({
            "name": "LPA Dealer",
            "currency_id": currency.id,
            "item_ids": [Command.create({
                "applied_on": "0_product_variant", "product_id": cls.hammer.id,
                "compute_price": "fixed", "fixed_price": 80.0,
            })],
        })
        cls.main_pos_config.write({
            "use_pricelist": True,
            "available_pricelist_ids": [Command.set((cls.retail | cls.dealer).ids)],
            "pricelist_id": cls.retail.id,
            "line_pricelist": True,
        })
        # Pos Employee2 may not change prices; Pos Employee1 may.
        cls.emp2.pos_access_change_price = False

    def _order(self, employee=None, user=None):
        """An order sent by ``user`` (the one the server trusts)."""
        self.main_pos_config.open_ui()
        Order = self.env["pos.order"].with_user(user) if user else self.env["pos.order"]
        return Order.create({
            "session_id": self.main_pos_config.current_session_id.id,
            "user_id": (user or self.env.user).id,
            "employee_id": employee.id if employee else False,
            "pricelist_id": self.retail.id,
            "amount_tax": 0.0,
            "amount_total": 80.0,
            "amount_paid": 0.0,
            "amount_return": 0.0,
            "lines": [Command.create({
                "product_id": self.hammer.id,
                "qty": 1,
                "price_unit": 80.0,
                "price_subtotal": 80.0,
                "price_subtotal_incl": 80.0,
                "line_pricelist_id": self.dealer.id,
            })],
        }).with_env(self.env)

    def test_the_register_follows_the_access(self):
        self.main_pos_config.line_pricelist_ask = True
        self.main_pos_config.with_user(self.pos_admin).open_ui()
        self.start_pos_tour("pos_order_line_pricelist_employee_access_tour", login="pos_admin")
        orders = self.main_pos_config.current_session_id.order_ids.filtered(
            lambda order: order.state == "paid"
        ).sorted("id")
        self.assertEqual(orders.employee_id, self.emp2 | self.emp1)
        self.assertFalse(orders[0].lines.line_pricelist_id)
        self.assertEqual(orders[0].lines.price_unit, 100.0)
        self.assertEqual(orders[1].lines.line_pricelist_id, self.dealer)
        self.assertEqual(orders[1].lines.price_unit, 80.0)

    def test_the_server_follows_the_access_of_the_employee(self):
        order = self._order(employee=self.emp1)
        self.assertEqual(order.lines.line_pricelist_id, self.dealer)
        order = self._order(employee=self.emp2)
        self.assertFalse(order.lines.line_pricelist_id)
        self.assertEqual(order.lines.price_unit, 80.0)
        self.assertIn("may not change the pricelist of a line", order.message_ids[0].body)

    def test_the_access_narrows_even_a_manager(self):
        # An advanced employee may choose with Only Managers, but not
        # without the access.
        self.main_pos_config.line_pricelist_manager_only = True
        self.assertTrue(self._order(employee=self.manager2).lines.line_pricelist_id)
        self.manager2.pos_access_change_price = False
        self.assertFalse(self._order(employee=self.manager2).lines.line_pricelist_id)

    def test_without_employee_login_the_employee_of_the_user(self):
        self.main_pos_config.module_pos_hr = False
        # Test Employee 3 is the employee of pos_user.
        self.assertEqual(self.pos_user.employee_id, self.emp3)
        self.assertTrue(self._order(user=self.pos_user).lines.line_pricelist_id)
        self.emp3.pos_access_change_price = False
        self.assertFalse(self._order(user=self.pos_user).lines.line_pricelist_id)

    def test_a_refund_keeps_the_pricelist_without_the_access(self):
        order = self._order(employee=self.emp1)
        refund = self.env["pos.order"].create({
            "session_id": order.session_id.id,
            "employee_id": self.emp2.id,
            "pricelist_id": self.retail.id,
            "amount_tax": 0.0,
            "amount_total": -80.0,
            "amount_paid": 0.0,
            "amount_return": 0.0,
            "lines": [Command.create({
                "product_id": self.hammer.id,
                "qty": -1,
                "price_unit": 80.0,
                "price_subtotal": -80.0,
                "price_subtotal_incl": -80.0,
                "refunded_orderline_id": order.lines.id,
                "line_pricelist_id": self.dealer.id,
            })],
        })
        self.assertEqual(refund.lines.line_pricelist_id, self.dealer)
