from odoo import models


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _pos_session_delivery_destination(self):
        """Where the delivery of the session takes the goods of this order
        when the deliveries are grouped at closing, as Point of Sale decides
        it (pos.session._create_picking_at_end_of_session): the customer
        location of its customer, else the destination of the operation
        type of the point of sale."""
        self.ensure_one()
        picking_type = self.session_id.config_id.picking_type_id
        session_destination = (
            picking_type.default_location_dest_id
            or self.env["stock.warehouse"]._get_partner_locations()[0]
        )
        return self.partner_id.property_stock_customer or session_destination

    def _goes_in_pos_session_delivery(self):
        """The goods of this order leave in a delivery of its session,
        grouped at closing: Point of Sale leaves out the orders to ship
        later and those with deliveries of their own (made at once)."""
        self.ensure_one()
        return bool(self.session_id) and not self.shipping_date and not self.picking_ids

    def _get_pos_session_deliveries(self):
        """The deliveries of their sessions (grouped at closing) that took
        the goods of these orders: same session, no order of their own,
        goods leaving an internal location for the destination of the
        order."""
        Picking = self.env["stock.picking"].sudo()
        deliveries = Picking
        for order in self:
            if not order._goes_in_pos_session_delivery():
                continue
            deliveries |= Picking.search(
                [
                    ("pos_session_id", "=", order.session_id.id),
                    ("pos_order_id", "=", False),
                    ("location_id.usage", "=", "internal"),
                    ("location_dest_id", "=", order._pos_session_delivery_destination().id),
                ]
            )
        return deliveries.with_env(self.env)
