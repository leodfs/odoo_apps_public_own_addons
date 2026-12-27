from odoo import api, fields, models


class PosPrepStageHistory(models.Model):
    _inherit = "pos.prep.stage.history"

    # Copied from the kitchen order when the entry is written: Odoo deletes
    # the kitchen orders of the day before and the history stays
    employee_id = fields.Many2one(
        "hr.employee",
        string="Responsible Employee",
        ondelete="set null",
        index="btree_not_null",
        readonly=True,
    )

    @api.model
    def _kitchen_history_values(self, prep_order, stage, date_start):
        values = super()._kitchen_history_values(prep_order, stage, date_start)
        values["employee_id"] = prep_order.employee_id.id
        return values

    @api.model
    def _kitchen_fill_employee(self):
        """Entries written before this module: the employee of their kitchen
        order, while it still exists."""
        entries = self.sudo().search(
            [("employee_id", "=", False), ("prep_order_id.employee_id", "!=", False)]
        )
        for entry in entries:
            entry.employee_id = entry.prep_order_id.employee_id
        return entries
