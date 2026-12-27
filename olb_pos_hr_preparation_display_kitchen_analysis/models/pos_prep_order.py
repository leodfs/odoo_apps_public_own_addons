from odoo import api, fields, models


class PosPrepOrder(models.Model):
    _inherit = "pos.prep.order"

    # Kept as in 18.0: the employee who sent this order to the kitchen. The
    # point of sale order can be sent several times and change hands, so the
    # value is taken when the kitchen order is created and is not followed.
    employee_id = fields.Many2one(
        "hr.employee",
        string="Responsible Employee",
        compute="_compute_employee_id",
        store=True,
        # Taken on creation, before the cashier of the order can change
        precompute=True,
        readonly=False,
        index="btree_not_null",
    )

    @api.depends("pos_order_id")
    def _compute_employee_id(self):
        for order in self:
            order.employee_id = order.pos_order_id.employee_id

    @api.model
    def _kitchen_analysis_fields(self):
        return super()._kitchen_analysis_fields() + ["employee_id"]
