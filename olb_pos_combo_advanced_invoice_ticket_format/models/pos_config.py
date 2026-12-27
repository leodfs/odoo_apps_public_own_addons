from odoo import fields, models


class PosConfig(models.Model):
    _inherit = 'pos.config'

    hide_combo_components_invoice = fields.Boolean(
        string='Hide Combo Components on Invoice',
        default=False,
    )
