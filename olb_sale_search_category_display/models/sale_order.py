from odoo import api, models

from odoo.addons.olb_product_search_category_display.tools import add_category_context

# Product fields of the order lines that can be edited: in the list and in
# the line form (the kanban of the phone only displays them).
ORDER_LINE_PRODUCT_FIELDS = (
    "//field[@name='order_line']/*[self::list or self::form]"
    "//field[@name='product_template_id' or @name='product_id']"
)


class SaleOrder(models.Model):
    _inherit = "sale.order"

    @api.model
    def _get_view(self, view_id=None, view_type="form", **options):
        arch, view = super()._get_view(view_id, view_type, **options)
        if view_type == "form":
            # The options of the company of the order apply.
            add_category_context(arch, ORDER_LINE_PRODUCT_FIELDS, company="parent.company_id")
        return arch, view
