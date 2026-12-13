from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    stock_audit_inventory_mode = fields.Selection(
        selection=[
            ("perpetual", "Perpetual: every purchase changes the stock"),
            ("periodic", "Periodic: the stock is only counted at the close"),
        ],
        string="Inventory Method",
        help="Until this is answered, the circuit check reports as not "
        "evaluable rather than raising the whole of the purchases as a "
        "difference.",
    )
    stock_audit_circuit_ids = fields.One2many(
        comodel_name="stock.audit.circuit",
        inverse_name="company_id",
        string="Stock Circuits",
    )

    def action_open_stock_audit_circuit(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Stock circuits"),
            "res_model": "stock.audit.circuit",
            "view_mode": "list,form",
            "domain": [("company_id", "=", self.id)],
            "context": {"default_company_id": self.id},
        }
