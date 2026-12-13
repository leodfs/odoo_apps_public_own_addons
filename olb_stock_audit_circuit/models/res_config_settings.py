from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    stock_audit_inventory_mode = fields.Selection(
        related="company_id.stock_audit_inventory_mode", readonly=False
    )

    def action_open_stock_audit_circuit(self):
        return self.company_id.action_open_stock_audit_circuit()
