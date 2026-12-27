from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def _load_pos_self_data_fields(self, config):
        # The kiosk and the mobile menu are open to anyone: the minimum
        # prices stay with the registers of the company.
        fields = super()._load_pos_self_data_fields(config)
        return [name for name in fields if name != "pos_min_prices"]
