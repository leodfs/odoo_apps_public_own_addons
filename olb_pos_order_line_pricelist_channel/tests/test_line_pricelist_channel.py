from odoo import Command
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.test_frontend import TestPointOfSaleHttpCommon


@tagged("post_install", "-at_install")
class TestPosLinePricelistChannel(TestPointOfSaleHttpCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The messages checked below are the English ones, whatever languages
        # the database has; the tour reads English texts and amounts too.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        cls.env["res.lang"]._activate_lang("en_US")
        (cls.pos_user | cls.pos_admin).lang = "en_US"
        cls.env.ref("base.group_user").implied_ids |= cls.env.ref("product.group_product_pricelist")
        cls.hammer, cls.saw = cls.env["product.product"].create([
            {"name": "LPC Hammer", "list_price": 100.0, "available_in_pos": True, "taxes_id": False},
            {"name": "LPC Saw", "list_price": 50.0, "available_in_pos": True, "taxes_id": False},
        ])
        currency = cls.main_pos_config.currency_id
        Pricelist = cls.env["product.pricelist"]
        cls.retail = Pricelist.create({"name": "LPC Retail", "currency_id": currency.id})
        # Sells only the hammer.
        cls.hammers = Pricelist.create({
            "name": "LPC Hammers",
            "currency_id": currency.id,
            "pos_only_own_products": True,
            "item_ids": [Command.create({
                "applied_on": "0_product_variant", "product_id": cls.hammer.id,
                "compute_price": "fixed", "fixed_price": 90.0,
            })],
        })
        # Sells everything: a global rule.
        cls.dealer = Pricelist.create({
            "name": "LPC Dealer",
            "currency_id": currency.id,
            "pos_only_own_products": True,
            "item_ids": [Command.create({
                "applied_on": "3_global", "compute_price": "percentage", "percent_price": 20.0,
            })],
        })
        cls.main_pos_config.write({
            "use_pricelist": True,
            "available_pricelist_ids": [Command.set((cls.retail | cls.hammers | cls.dealer).ids)],
            "pricelist_id": cls.retail.id,
            "line_pricelist": True,
            "pricelist_channel_restrict": True,
        })

    def _order(self, product, line_pricelist, price_unit, **extra):
        self.main_pos_config.open_ui()
        return self.env["pos.order"].create({
            "session_id": self.main_pos_config.current_session_id.id,
            "pricelist_id": self.retail.id,
            "amount_tax": 0.0,
            "amount_total": price_unit,
            "amount_paid": 0.0,
            "amount_return": 0.0,
            "lines": [Command.create({
                "product_id": product.id,
                "qty": 1,
                "price_unit": price_unit,
                "price_subtotal": price_unit,
                "price_subtotal_incl": price_unit,
                "line_pricelist_id": line_pricelist.id,
            })],
            **extra,
        })

    def test_the_register_offers_only_pricelists_that_sell_the_product(self):
        self.main_pos_config.with_user(self.pos_user).open_ui()
        self.start_pos_tour("pos_order_line_pricelist_channel_tour")
        order = self.main_pos_config.current_session_id.order_ids.filtered(
            lambda o: o.state == "paid"
        )
        hammer_line = order.lines.filtered(lambda line: line.product_id == self.hammer)
        self.assertEqual(hammer_line.line_pricelist_id, self.hammers)
        self.assertEqual(hammer_line.price_unit, 90.0)
        self.assertFalse(order.pricelist_channel_mismatch)

    def test_the_server_keeps_only_pricelists_that_sell_the_product(self):
        order = self._order(self.hammer, self.hammers, 90.0)
        self.assertEqual(order.lines.line_pricelist_id, self.hammers)
        order = self._order(self.saw, self.dealer, 40.0)
        self.assertEqual(order.lines.line_pricelist_id, self.dealer)
        order = self._order(self.saw, self.hammers, 45.0)
        self.assertFalse(order.lines.line_pricelist_id)
        self.assertEqual(order.lines.price_unit, 45.0)
        self.assertEqual(order.lines.applied_pricelist_id, self.retail)
        self.assertIn("does not sell their product", order.message_ids[0].body)
        self.assertIn("LPC Saw: LPC Hammers", order.message_ids[0].body)

    def test_only_where_the_pricelist_restricts(self):
        # Without the option on the point of sale, or for self ordering, the
        # pricelist sells everything, as in POS Pricelist Channel.
        self.main_pos_config.pricelist_channel_restrict = False
        order = self._order(self.saw, self.hammers, 45.0)
        self.assertEqual(order.lines.line_pricelist_id, self.hammers)
        self.main_pos_config.pricelist_channel_restrict = True
        self.hammers.pos_only_own_products = False
        order = self._order(self.saw, self.hammers, 45.0)
        self.assertEqual(order.lines.line_pricelist_id, self.hammers)

    def test_a_rule_out_of_its_dates_does_not_sell(self):
        self.hammers.item_ids.date_end = "2000-01-01 00:00:00"
        order = self._order(self.hammer, self.hammers, 90.0)
        self.assertFalse(order.lines.line_pricelist_id)

    def test_a_refund_keeps_the_pricelist_of_the_line_it_refunds(self):
        order = self._order(self.hammer, self.hammers, 90.0)
        # The rule is gone since: the refund still gives back what was sold.
        self.hammers.item_ids.unlink()
        refund = self.env["pos.order"].create({
            "session_id": order.session_id.id,
            "pricelist_id": self.retail.id,
            "amount_tax": 0.0,
            "amount_total": -90.0,
            "amount_paid": 0.0,
            "amount_return": 0.0,
            "lines": [Command.create({
                "product_id": self.hammer.id,
                "qty": -1,
                "price_unit": 90.0,
                "price_subtotal": -90.0,
                "price_subtotal_incl": -90.0,
                "refunded_orderline_id": order.lines.id,
                "line_pricelist_id": self.hammers.id,
            })],
        })
        self.assertEqual(refund.lines.line_pricelist_id, self.hammers)
