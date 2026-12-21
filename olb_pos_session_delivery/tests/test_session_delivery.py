from odoo import Command
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.common import TestPoSCommon


@tagged("post_install", "-at_install")
class TestSessionDelivery(TestPoSCommon):
    """Which delivery of the session took the goods of each order, as
    pos.session._create_picking_at_end_of_session groups them."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.config = cls.basic_config
        cls.stock = cls.config.picking_type_id.default_location_src_id
        cls.customers = cls.env.ref("stock.stock_location_customers")
        cls.special = cls.env["stock.location"].create(
            {"name": "Special customers", "usage": "customer", "location_id": cls.customers.location_id.id}
        )
        cls.customer = cls.env["res.partner"].create({"name": "Special Customer"})
        cls.customer.property_stock_customer = cls.special
        cls.product = cls.create_product("Garden hose 15 m", cls.categ_basic, 20.0)

    def setUp(self):
        super().setUp()
        self.open_new_session()
        self.session = self.pos_session

    def _order(self, **values):
        return self.env["pos.order"].create(
            {
                "session_id": self.session.id,
                "amount_tax": 0,
                "amount_total": 20,
                "amount_paid": 0,
                "amount_return": 0,
                "lines": [
                    Command.create(
                        {
                            "product_id": self.product.id,
                            "qty": 1,
                            "price_unit": 20,
                            "price_subtotal": 20,
                            "price_subtotal_incl": 20,
                        }
                    )
                ],
                **values,
            }
        )

    def _delivery(self, destination, source=None, **values):
        source = source or self.stock
        return self.env["stock.picking"].create(
            {
                "picking_type_id": self.config.picking_type_id.id,
                "location_id": source.id,
                "location_dest_id": destination.id,
                "pos_session_id": self.session.id,
                **values,
            }
        )

    def test_the_destination_is_the_one_point_of_sale_uses(self):
        common = self._order()
        special = self._order(partner_id=self.customer.id)
        self.assertEqual(
            common._pos_session_delivery_destination(), self.config.picking_type_id.default_location_dest_id
        )
        self.assertEqual(special._pos_session_delivery_destination(), self.special)
        # Without a destination on the operation type: the customer location
        # Point of Sale falls back to.
        self.config.picking_type_id.default_location_dest_id = False
        self.assertEqual(
            common._pos_session_delivery_destination(),
            self.env["stock.warehouse"]._get_partner_locations()[0],
        )

    def test_each_order_in_the_delivery_of_its_destination(self):
        common_order = self._order()
        special_order = self._order(partner_id=self.customer.id)
        later = self._order(shipping_date="2026-12-31")
        own_order = self._order()
        common = self._delivery(self.customers)
        to_special = self._delivery(self.special)
        own = self._delivery(self.customers, pos_order_id=own_order.id)
        back = self._delivery(self.stock, source=self.customers)
        # From the order.
        self.assertEqual(common_order._get_pos_session_deliveries(), common)
        self.assertEqual(special_order._get_pos_session_deliveries(), to_special)
        self.assertFalse(later._get_pos_session_deliveries())
        self.assertFalse(own_order._get_pos_session_deliveries())
        self.assertEqual((common_order | special_order)._get_pos_session_deliveries(), common | to_special)
        # From the delivery.
        self.assertEqual(common._get_pos_session_delivery_orders(), common_order)
        self.assertEqual(to_special._get_pos_session_delivery_orders(), special_order)
        self.assertFalse(own._get_pos_session_delivery_orders())
        self.assertFalse(back._get_pos_session_delivery_orders())
