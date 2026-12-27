from odoo import models

from odoo.addons.olb_sale_min_price_control.models.sale_order_line import NET_PRICE_FIELDS


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    def _min_price_depends(self):
        return super()._min_price_depends() + ["applied_pricelist_id"]

    def _get_min_price_pricelist(self):
        # The pricelist the line is priced with, its own one included
        self.ensure_one()
        return self.applied_pricelist_id or super()._get_min_price_pricelist()

    def write(self, vals):
        # Written without the form (import, API), the pricelist of the line
        # alone prices the line again: a confirmed order is watched as for a
        # change of its price.
        if "line_pricelist_id" not in vals or NET_PRICE_FIELDS & set(vals):
            return super().write(vals)
        with self.order_id._min_price_watch_confirmed():
            return super().write(vals)
