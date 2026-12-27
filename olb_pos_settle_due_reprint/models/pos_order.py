from odoo import api, models
from odoo.fields import Domain


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _paid_orders_domain_for_list(self, config_id, domain):
        """The domain of Odoo's order list (``search_paid_order_ids``)."""
        pos_config = self.env["pos.config"].browse(config_id)
        return Domain(domain) & Domain([
            "|",
            ("state", "not in", ["cancel", "draft"]),
            "&",
            ("state", "!=", "draft"),
            ("is_refund", "=", True),
            ("config_id", "in", [config_id] + pos_config.trusted_config_ids.ids),
            ("config_id.currency_id", "=", pos_config.currency_id.id),
        ])

    @api.model
    def search_paid_order_ids(self, config_id, domain, limit, offset):
        """Keep the paid orders without product lines in the order list.

        Odoo dates each order of the list by its last line, so an order
        without lines (a settlement or a deposit made in 18.0) is left out
        and cannot be found nor printed again.
        """
        result = super().search_paid_order_ids(config_id, domain, limit, offset)
        listed = {order_id for order_id, _date in result["ordersInfo"]}
        # Odoo listed every order of the page: nothing was left out, so the
        # page is not searched a second time.
        expected = max(0, min(limit or result["totalCount"], result["totalCount"] - (offset or 0)))
        if len(listed) >= expected:
            return result
        orders = self.search(
            self._paid_orders_domain_for_list(config_id, domain),
            limit=limit, offset=offset, order="create_date desc",
        )
        line_less = orders.filtered(lambda order: order.id not in listed and not order.lines)
        if not line_less:
            return result
        dates = dict(result["ordersInfo"])
        dates.update({order.id: order.write_date for order in line_less})
        result["ordersInfo"] = [(order.id, dates[order.id]) for order in orders if order.id in dates]
        return result
