from odoo import models

# The day Odoo dates the cost a product is created with (datetime.min), as
# the client can send it back in the domain
OPENING_VALUE_DATE = "0001-01-01 00:00:00"


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _get_kardex_history_products(self):
        return self.product_variant_ids

    def action_open_valuation_cost_history(self):
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "olb_stock_product_cost_change_log.action_stock_kardex_layer"
        )
        list_view = self.env.ref("olb_product_purchase_cost_history_kardex.stock_kardex_layer_view_list_cost")
        action.update({
            "name": self.env._("Valuation History"),
            "domain": [("product_id", "in", self._get_kardex_history_products().ids)],
            "views": [(list_view.id, "list"), (False, "form")],
            "context": {},
        })
        return action

    def action_open_valuation_cost_changes(self):
        """The changes of the cost that values the stock made by hand, as
        Odoo keeps them (product.value), without the cost a product was
        created with (dated on the first possible day by Odoo)."""
        self.ensure_one()
        list_view = self.env.ref("olb_product_purchase_cost_history_kardex.product_value_view_list_cost")
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Valuation Cost Changes"),
            "res_model": "product.value",
            "domain": [
                ("product_id", "in", self._get_kardex_history_products().ids),
                ("move_id", "=", False),
                ("lot_id", "=", False),
                ("date", "!=", OPENING_VALUE_DATE),
            ],
            "views": [(list_view.id, "list"), (False, "form")],
            "context": {"create": False},
        }


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _get_kardex_history_products(self):
        return self

    def action_open_valuation_cost_history(self):
        return ProductTemplate.action_open_valuation_cost_history(self)

    def action_open_valuation_cost_changes(self):
        return ProductTemplate.action_open_valuation_cost_changes(self)
