from odoo import _, api, models


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    def _get_line_pricelist_refusal(self):
        reason = super()._get_line_pricelist_refusal()
        if reason == "foreign" or self._is_line_pricelist_inherited():
            return reason
        if not self._line_pricelist_channel_sells_product():
            return "channel"
        return reason

    def _line_pricelist_channel_sells_product(self):
        """The pricelist of the line sells its product: it does not restrict
        this order (point of sale without the option, self ordering) or sells
        only its products and a rule in force reaches this one, as in POS
        Pricelist Channel."""
        self.ensure_one()
        order = self.order_id
        pricelist = self.line_pricelist_id
        if not (
            pricelist.pos_only_own_products
            and order.config_id.pricelist_channel_restrict
            and (order.source or "pos") == "pos"
        ):
            return True
        return bool(pricelist._pos_channel_allowed_products(self.product_id, order.date_order))

    @api.model
    def _get_line_pricelist_refusal_messages(self):
        messages = super()._get_line_pricelist_refusal_messages()
        messages["channel"] = _(
            "These lines came with a pricelist that does not sell their product; "
            "their price was kept and the pricelist removed:"
        )
        return messages
