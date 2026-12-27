from odoo import models


class PosConfig(models.Model):
    _inherit = "pos.config"

    def _may_choose_line_pricelist(self, order, authorized=None):
        """Also needs *Access Change Price* (POS Employee Access): the
        employee of the order or, without employee login, the employee of
        the user sending it (not the user the order claims). A user without
        employee is not restricted, as at the register."""
        if not super()._may_choose_line_pricelist(order, authorized=authorized):
            return False
        employee = order.employee_id or self.env.user.sudo().employee_id
        return not employee or bool(employee.sudo().pos_access_change_price)
