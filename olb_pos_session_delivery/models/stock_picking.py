from odoo import models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    def _get_pos_session_delivery_orders(self):
        """The orders whose goods this delivery of a session (grouped at
        closing) took: those Point of Sale puts in it, with its destination
        (see ``pos.order._goes_in_pos_session_delivery``). A delivery of one
        order, or a return of the session (goods coming back), takes none."""
        self.ensure_one()
        if self.pos_order_id or not self.pos_session_id or self.location_id.usage != "internal":
            return self.env["pos.order"]
        return self.pos_session_id.order_ids.filtered(
            lambda order: order._goes_in_pos_session_delivery()
            and order._pos_session_delivery_destination() == self.location_dest_id
        )
