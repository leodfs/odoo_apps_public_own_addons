from odoo import api, models


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    @api.model_create_multi
    def create(self, vals_list):
        # A sales order paid at the register keeps, on each line, the
        # pricelist its line was priced with in the sales order.
        sale_line_ids = [
            vals["sale_order_line_id"] for vals in vals_list
            if vals.get("sale_order_line_id") and not vals.get("line_pricelist_id")
        ]
        if sale_line_ids:
            sale_lines = self.env["sale.order.line"].browse(sale_line_ids)
            pricelist_by_line = {line.id: line.line_pricelist_id.id for line in sale_lines.sudo()}
            for vals in vals_list:
                pricelist_id = pricelist_by_line.get(vals.get("sale_order_line_id"))
                if pricelist_id and not vals.get("line_pricelist_id"):
                    vals["line_pricelist_id"] = pricelist_id
        return super().create(vals_list)

    def _is_line_pricelist_inherited(self):
        return super()._is_line_pricelist_inherited() or (
            bool(self.sale_order_line_id)
            and self.sale_order_line_id.sudo().line_pricelist_id == self.line_pricelist_id
        )
