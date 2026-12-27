from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    pos_hide_combo_components_invoice = fields.Boolean(
        related="pos_config_id.hide_combo_components_invoice",
        readonly=False,
    )
