from odoo import Command
from odoo.tests import new_test_user, tagged

from odoo.addons.point_of_sale.tests.common import TestPoSCommon
from odoo.addons.point_of_sale.tests.test_frontend import TestPointOfSaleHttpCommon
from odoo.addons.olb_pos_min_price_control.models.pos_order import VALIDATING_KEY, PosMinPriceError
from odoo.addons.olb_pos_min_price_control.tests.test_pos_min_price import _setup_margins


@tagged("post_install", "-at_install")
class TestPosMinPriceLinePricelist(TestPoSCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.config = cls.basic_config
        category = cls.env["product.category"].create({"name": "Tools"})
        cls.drill = cls.create_product("Drill", category, 10.0)
        cls.drill.taxes_id = False
        cls.wholesale = cls.env["product.pricelist"].create({
            "name": "Wholesale", "currency_id": cls.company_currency.id})
        # Cost 100: minimum 130 with the sales price, 140 with the wholesale pricelist
        _setup_margins(cls.env, cls.env.company, cls.drill.product_tmpl_id, pricelist=cls.wholesale)
        cls.config.write({
            "use_pricelist": True,
            "available_pricelist_ids": [Command.set((cls.currency_pricelist | cls.wholesale).ids)],
            "pricelist_id": cls.currency_pricelist.id,
            "line_pricelist": True,
        })
        cls.env.company.min_price_mode = "blocking"
        # Synchronised by a cashier not allowed below the minimum
        cls.cashier = new_test_user(
            cls.env, login="pos_min_line_cashier", groups="base.group_user,point_of_sale.group_pos_user")

    def setUp(self):
        super().setUp()
        self.open_new_session()

    def _sync(self, line_pricelist=None, priced_with=None):
        """An order of the pricelist of the point of sale with one drill,
        priced with ``priced_with`` (by default the pricelist of the order)."""
        order_pricelist = self.pricelist
        self.pricelist = priced_with or order_pricelist
        try:
            data = self.create_ui_order_data([(self.drill, 1)])
        finally:
            self.pricelist = order_pricelist
        data["pricelist_id"] = order_pricelist.id
        if line_pricelist:
            data["lines"][0][2]["line_pricelist_id"] = line_pricelist.id
        self.env["pos.order"].with_user(self.cashier).with_context(**{VALIDATING_KEY: data["uuid"]}).sync_from_ui([data])
        return self.env["pos.order"].search([("uuid", "=", data["uuid"])])

    def test_the_pricelist_of_the_line_gives_the_minimum(self):
        # 130 is the minimum of the pricelist of the order ...
        order = self._sync()
        self.assertEqual(order.state, "paid")
        self.assertFalse(order.below_min_price)
        # ... but below the one of the pricelist of the line (140)
        with self.assertRaises(PosMinPriceError) as error:
            self._sync(line_pricelist=self.wholesale)
        self.assertIn("140", str(error.exception))
        order = self._sync(line_pricelist=self.wholesale, priced_with=self.wholesale)
        self.assertEqual(order.lines.applied_pricelist_id, self.wholesale)
        self.assertAlmostEqual(order.lines.price_unit, 140.0)
        self.assertEqual(order.state, "paid")
        self.assertFalse(order.below_min_price)


@tagged("post_install", "-at_install")
class TestPosMinPriceLinePricelistTour(TestPointOfSaleHttpCommon):

    def test_the_register_uses_the_minimum_of_the_line_pricelist(self):
        company = self.main_pos_config.company_id
        company.min_price_mode = "blocking"
        self.env.ref("base.user_admin").group_ids -= self.env.ref(
            "olb_product_margin_pricing.group_below_min_price")
        self.env.ref("base.group_user").implied_ids |= self.env.ref("product.group_product_pricelist")
        currency = self.main_pos_config.currency_id
        retail = self.env["product.pricelist"].create({"name": "MP Retail", "currency_id": currency.id})
        wholesale = self.env["product.pricelist"].create({"name": "MP Wholesale", "currency_id": currency.id})
        _setup_margins(self.env, company, self.desk_pad, pricelist=wholesale)
        self.main_pos_config.write({
            "use_pricelist": True,
            "available_pricelist_ids": [Command.set((retail | wholesale).ids)],
            "pricelist_id": retail.id,
            "line_pricelist": True,
            "manual_discount": True,
        })
        self.main_pos_config.with_user(self.pos_user).open_ui()
        # The steps of the standard point of sale tours are written in English
        self.env["res.lang"]._activate_lang("en_US")
        self.pos_user.lang = "en_US"
        self.start_pos_tour("pos_min_price_line_pricelist_tour", login="pos_user")
        paid = self.main_pos_config.current_session_id.order_ids.filtered(lambda order: order.state == "paid")
        self.assertEqual(len(paid), 1)
        self.assertEqual(paid.lines.line_pricelist_id, wholesale)
        self.assertFalse(paid.below_min_price)
