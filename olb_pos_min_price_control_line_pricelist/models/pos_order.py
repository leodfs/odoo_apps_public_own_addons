from odoo import models


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    def _get_min_price_pricelist(self):
        # A line priced with a pricelist of its own (or of its combo) takes the
        # minimum of that pricelist.
        self.ensure_one()
        return self.applied_pricelist_id or super()._get_min_price_pricelist()
