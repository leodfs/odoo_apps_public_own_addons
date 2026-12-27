from contextlib import contextmanager
from contextvars import ContextVar

from markupsafe import Markup

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

from odoo.addons.olb_sale_min_price_control.models.sale_order_line import min_price_approval_write

# Set while the online shop creates the cart of a customer
_WEB_CART = ContextVar("sale_min_price_web_cart", default=False)


@contextmanager
def web_cart_creation():
    token = _WEB_CART.set(True)
    try:
        yield
    finally:
        _WEB_CART.reset(token)


class SaleOrder(models.Model):
    _inherit = "sale.order"

    min_price_web_checkout = fields.Boolean(
        string="Website Checkout",
        readonly=True,
        copy=False,
        help="Cart of a customer in the online shop, at the prices of the shop: its "
        "checkout is not blocked by the minimum prices (a confirmed order below them "
        "is reviewed afterwards), until a user not allowed below the minimum changes "
        "its lines.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        if not _WEB_CART.get():
            return super().create(vals_list)
        for vals in vals_list:
            if vals.get("website_id"):
                vals["min_price_web_checkout"] = True
        with min_price_approval_write():
            return super().create(vals_list)

    @api.model
    def _get_min_price_protected_fields(self):
        return super()._get_min_price_protected_fields() | {"min_price_web_checkout"}

    def _is_min_price_exempt(self):
        self.ensure_one()
        if self.website_id and self.sudo().min_price_web_checkout:
            return True
        return super()._is_min_price_exempt()

    def _min_price_prices_changed(self, moved=False, sources=None):
        """The cart leaves the prices of the shop when lines of another order
        are brought into it, or a user not allowed below the minimum changes
        its lines in the backend (the shop itself works as superuser)."""
        result = super()._min_price_prices_changed(moved=moved, sources=sources)
        web_orders = self.sudo().filtered("min_price_web_checkout")
        if not web_orders:
            return result
        Line = self.env["sale.order.line"]
        # Lines of other carts of the shop (an abandoned cart merged by the
        # shop) keep the prices of the shop
        from_shop = bool(sources) and all(sources.sudo().mapped("min_price_web_checkout"))
        if (moved and not from_shop) or (not self.env.su and Line._is_min_price_internal_editor()):
            with min_price_approval_write():
                web_orders.write({"min_price_web_checkout": False})
            body = _("The lines of this website order were changed outside the shop: the minimum "
                     "prices apply to it from now on.")
            for order in web_orders:
                order.message_post(body=body)
        return result

    def _check_cart_is_ready_to_be_paid(self):
        result = super()._check_cart_is_ready_to_be_paid()
        if self._is_min_price_blocked():
            raise ValidationError(_(
                "This order is waiting for an internal approval of its prices: it can be paid "
                "once it is approved."))
        return result

    def action_confirm(self):
        result = super().action_confirm()
        self._schedule_min_price_web_review()
        return result

    def _schedule_min_price_web_review(self):
        """A website order confirmed with a line below the minimum: its
        salesperson reviews it."""
        for order in self.sudo().filtered(lambda order: order.min_price_web_checkout and order.below_min_price):
            if order.company_id.min_price_mode == "off":
                continue
            user = order._get_min_price_web_reviewer()
            if not user:
                continue
            rows = order.order_line.filtered("below_min_price")._get_min_price_summary()
            order.activity_schedule(
                "mail.mail_activity_data_todo",
                user_id=user.id,
                summary=_("Review the prices below the minimum"),
                note=Markup("<p>%s</p><ul>%s</ul>") % (
                    _("This website order was confirmed with prices below the minimum:"),
                    Markup().join(Markup("<li>%s</li>") % row for row in rows),
                ),
            )

    def _get_min_price_web_reviewer(self):
        self.ensure_one()
        return (
            self.user_id
            or self.website_id.salesperson_id
            or self.team_id.user_id
        ).filtered(lambda user: user.active and user._is_internal())[:1]
