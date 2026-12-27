from odoo import Command
from odoo.exceptions import UserError, ValidationError
from odoo.tests import tagged

from odoo.addons.olb_product_margin_pricing.tests.common import MarginPricingCommon
from odoo.addons.olb_sale_min_price_control.tests.test_sale_min_price import SaleMinPriceCommon


@tagged("post_install", "-at_install")
class TestLinePricelistMinPrice(MarginPricingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.user.group_ids |= cls.env.ref("sales_team.group_sale_manager")
        cls._assign()
        # Cost 100 with VAT: 130 (sales price), 125, 140 and 150 with VAT
        cls._set_cost(cls.template, 100.0)
        (cls.pricelist_1 | cls.pricelist_2).write({"line_selectable": True})
        cls.customer = cls.env["res.partner"].create({"name": "Line Pricelist Customer"})

    def test_the_pricelist_of_the_line_gives_the_minimum(self):
        order = self.env["sale.order"].create({
            "partner_id": self.customer.id,
            "pricelist_id": self.pricelist_1.id,
            "order_line": [Command.create({"product_id": self.drill.id})],
        })
        line = order.order_line
        self.assertAlmostEqual(line.min_price_unit_taxed, 125.0, places=2)
        line.line_pricelist_id = self.pricelist_2
        self.assertEqual(line.applied_pricelist_id, self.pricelist_2)
        self.assertAlmostEqual(line.min_price_unit_taxed, 140.0, places=2)
        self.assertFalse(line.below_min_price)
        # The price of the first pricelist is below the minimum of the second
        line.price_unit = round(125.0 / 1.18, 2)
        self.assertTrue(line.below_min_price)
        # Back to the pricelist of the order
        line.line_pricelist_id = False
        self.assertAlmostEqual(line.min_price_unit_taxed, 125.0, places=2)


@tagged("post_install", "-at_install")
class TestLinePricelistMinPriceControl(SaleMinPriceCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        group = cls.env.ref("olb_sale_order_line_pricelist.group_sale_line_pricelist")
        for user in (cls.seller, cls.seller_all, cls.boss):
            user.group_ids |= group
        cls.half_price = cls.env["product.pricelist"].create({
            "name": "Half Price",
            "line_selectable": True,
            "item_ids": [Command.create({
                "applied_on": "3_global", "compute_price": "percentage", "percent_price": 50.0})],
        })

    def test_the_pricelist_of_a_line_does_not_lower_a_confirmed_order(self):
        # Written alone (import, API), the pricelist prices the line again
        self.env.company.min_price_mode = "blocking"
        order = self._order(user=self.seller_all)
        order.with_user(self.seller_all).action_confirm()
        line = order.order_line
        with self.assertRaises(ValidationError):
            line.with_user(self.seller_all).write({"line_pricelist_id": self.half_price.id})
        self.assertFalse(order.below_min_price)
        # A user allowed below the minimum may
        line.with_user(self.boss).write({"line_pricelist_id": self.half_price.id})
        self.assertTrue(line.below_min_price)

    def test_the_pricelist_of_a_line_undoes_the_approval(self):
        self.env.company.min_price_mode = "blocking"
        order = self._order(price=100.0, user=self.seller)
        order.with_user(self.boss).action_approve_min_prices()
        line = order.order_line
        line.with_user(self.seller).write({"line_pricelist_id": self.half_price.id})
        self.assertTrue(line.below_min_price)
        self.assertFalse(order.min_price_approved_by_id)
        with self.assertRaises(UserError):
            order.with_user(self.seller).action_confirm()
        # The allowed user changing it approves the prices as they are
        order.with_user(self.boss).action_approve_min_prices()
        line.with_user(self.boss).write({"line_pricelist_id": False})
        line.with_user(self.boss).write({"line_pricelist_id": self.half_price.id})
        self.assertTrue(order.min_price_approved)
