from odoo import models


class SaleReport(models.Model):
    _inherit = "sale.report"

    def _available_additional_pos_fields(self):
        res = super()._available_additional_pos_fields()
        res["line_pricelist_id"] = "l.applied_pricelist_id"
        return res

    def _group_by_pos(self):
        return super()._group_by_pos() + ",\n            l.applied_pricelist_id"
