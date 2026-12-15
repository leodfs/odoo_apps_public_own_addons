from odoo import models


class MrpProduction(models.Model):
    _inherit = "mrp.production"

    def action_confirm_and_plan_batch(self):
        """Confirm and plan the selected draft orders one by one.

        An order that fails does not stop the others: what it wrote is undone
        and the error is posted on its chatter. Returns a notification with
        the result, so the user does not have to open each order.
        """
        confirmed = self.browse()
        failed = self.browse()
        for production in self:
            # Only draft orders are confirmed: an order already confirmed is
            # left untouched and gets no message saying otherwise.
            if production.state != "draft":
                continue
            try:
                # The savepoint undoes what a failed order already wrote (a lot,
                # moves) so it does not stay in the database with the others.
                with self.env.cr.savepoint():
                    production.action_confirm()
                    production.button_plan()
                production.message_post(
                    body=self.env._("Order confirmed and planned in bulk.")
                )
                confirmed |= production
            except Exception as e:
                production.message_post(
                    body=self.env._("Error while confirming/planning: %s", e)
                )
                failed |= production
        skipped = len(self) - len(confirmed) - len(failed)
        _ = self.env._
        confirmed_n, failed_n = len(confirmed), len(failed)
        parts = [
            _("%s order confirmed and planned", confirmed_n) if confirmed_n == 1
            else _("%s orders confirmed and planned", confirmed_n),
            _("%s with an error", failed_n) if failed_n == 1
            else _("%s with errors", failed_n),
            _("%s was not in draft", skipped) if skipped == 1
            else _("%s were not in draft", skipped),
        ]
        message = ", ".join(parts) + "."
        if failed:
            message += " " + self.env._(
                "See the error in the chatter of: %s", ", ".join(failed.mapped("name"))
            )
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": self.env._("Bulk confirmation"),
                "message": message,
                "type": "warning" if failed else "success",
                "sticky": bool(failed),
                "next": {"type": "ir.actions.act_window_close"},
            },
        }
