from unittest.mock import patch
from urllib.parse import urljoin

from odoo import Command
from odoo.exceptions import AccessError, UserError
from odoo.tests import HttpCase, new_test_user, tagged

from odoo.addons.olb_sale_min_price_control.tests.test_sale_min_price import QUOTATION_WAITING, SaleMinPriceCommon
from odoo.addons.website_sale.tests.common import MockRequest

ORDER_WAITING = ("This order is waiting for an internal approval of its prices: it can be paid "
                 "once it is approved.")
CHANGED = ("The lines of this website order were changed outside the shop: the minimum prices apply to "
           "it from now on.")


class SaleMinPriceWebsiteCommon(SaleMinPriceCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.company.min_price_mode = "blocking"
        cls.website = cls.env["website"].create({"name": "Min Price Shop", "company_id": cls.env.company.id})
        # The shop sells the drill 20 % off: below its minimum (130 with VAT)
        cls.shop_pricelist = cls.env["product.pricelist"].create({
            "name": "Shop", "website_id": cls.website.id, "sequence": 1,
            "currency_id": cls.env.company.currency_id.id,
            "item_ids": [Command.create({
                "applied_on": "1_product", "product_tmpl_id": cls.template.id,
                "compute_price": "percentage", "percent_price": 20.0,
                "date_start": "2020-01-01 00:00:00",
            })],
        })
        cls.template.write({"type": "service", "is_published": True})
        cls.customer.write({
            "street": "Av. Industrial 120", "city": "Lima", "zip": "15001",
            "country_id": cls.env.ref("base.pe").id, "email": "builder@example.com",
            "property_product_pricelist": cls.shop_pricelist.id,
        })
        cls.website.salesperson_id = cls.boss
        cls.portal = new_test_user(
            cls.env, login="min_price_web_portal", groups="base.group_portal", partner_id=cls.customer.id)


@tagged("post_install", "-at_install")
class TestSaleMinPriceWebsite(SaleMinPriceWebsiteCommon):
    """The cart, as the shop creates it (website._create_cart)."""

    def _cart(self, user):
        with MockRequest(self.env(user=user), website=self.website.with_user(user)) as request:
            cart = request.website._create_cart()
            cart._cart_add(product_id=self.drill.id, quantity=1)
        return self.env["sale.order"].browse(cart.id)

    def test_the_cart_of_the_shop_is_marked_and_not_blocked(self):
        cart = self._cart(self.portal)
        self.assertTrue(cart.min_price_web_checkout)
        self.assertTrue(cart.below_min_price)
        self.assertFalse(cart._is_min_price_blocked())
        # Nobody marks an order by hand
        order = self._order(price=100.0, user=self.seller)
        for user in (self.seller, self.boss):
            with self.assertRaises(AccessError):
                order.with_user(user).write({"min_price_web_checkout": True})
        # ...nor by putting a website on it
        order.with_user(self.seller).write({"website_id": self.website.id})
        self.assertTrue(order._is_min_price_blocked())
        with self.assertRaises(UserError):
            order.with_user(self.seller).action_confirm()

    def test_a_seller_changing_the_cart_brings_the_control_back(self):
        if not self.env.company.sale_discount_product_id:
            self.env.company.sale_discount_product_id = self.env["product.product"].create({
                "name": "Discount", "type": "service"})
        cart = self._cart(self.portal)
        self.assertTrue(cart.min_price_web_checkout)
        # A global discount of a seller (S4)
        wizard = self.env["sale.order.discount"].with_user(self.seller_all).with_context(
            active_id=cart.id).create({
                "sale_order_id": cart.id, "discount_type": "so_discount", "discount_percentage": 0.1})
        wizard.action_apply_discount()
        self.assertFalse(cart.min_price_web_checkout)
        self.assertTrue(cart._is_min_price_blocked())
        with self.assertRaises(UserError):
            cart.with_user(self.seller_all).action_confirm()
        self.assertMessage("olb_sale_min_price_control_website", CHANGED, cart.message_ids[:1].body)

    def test_the_shop_itself_keeps_the_mark(self):
        # The shop changes its carts as superuser (quantities, prices, rewards)
        cart = self._cart(self.portal)
        cart.sudo().with_user(self.seller_all).sudo().order_line.write({"product_uom_qty": 3})
        self.assertTrue(cart.min_price_web_checkout)

    def test_lines_brought_from_another_order(self):
        cart = self._cart(self.portal)
        quotation = self._order(price=50.0, user=self.seller)
        # An abandoned cart merged: its lines are not priced by the shop
        quotation.order_line.sudo().write({"order_id": cart.id})
        self.assertFalse(cart.min_price_web_checkout)
        self.assertTrue(cart._is_min_price_blocked())

    def test_carts_of_the_shop_merged(self):
        # M-2: an abandoned cart of the shop merged into another one, by the
        # shop (website_sale: abandoned_order.order_line.write({"order_id": ...}))
        abandoned = self._cart(self.portal)
        cart = self._cart(self.portal)
        messages = cart.message_ids
        abandoned.order_line.sudo().write({"order_id": cart.id})
        self.assertTrue(cart.min_price_web_checkout)
        self.assertFalse(cart._is_min_price_blocked())
        self.assertEqual(cart.message_ids, messages)

    def test_a_confirmed_order_below_the_minimum_is_reviewed(self):
        cart = self._cart(self.portal)
        cart.sudo().action_confirm()
        self.assertEqual(cart.state, "sale")
        activity = cart.activity_ids
        self.assertEqual(len(activity), 1)
        self.assertEqual(activity.user_id, self.boss)
        self.assertIn(self.drill.name, activity.note)
        # A seller who confirms a cart (paid by transfer, for instance) keeps it
        # at the prices of the shop
        cart = self._cart(self.portal)
        cart.with_user(self.seller_all).action_confirm()
        self.assertEqual(cart.state, "sale")
        self.assertTrue(cart.min_price_web_checkout)
        self.assertEqual(cart.activity_ids.user_id, self.boss)
        # Within the minimum: nothing to review
        self.shop_pricelist.item_ids.percent_price = 0.0
        cart = self._cart(self.portal)
        cart.sudo().action_confirm()
        self.assertFalse(cart.activity_ids)



@tagged("post_install", "-at_install")
class TestSaleMinPriceWebsiteHttp(SaleMinPriceWebsiteCommon, HttpCase):
    """The shop and its payment, through their controllers."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # A provider of its own, as the tests of the payment module do (code
        # "none", redirect form): no payment provider module is needed
        redirect_form = cls.env["ir.ui.view"].create({
            "name": "Minimum Price Redirect Form", "type": "qweb",
            "arch": '<form t-att-action="api_url" method="post"/>',
        })
        cls.method = cls.env.ref("payment.payment_method_unknown").sudo()
        cls.provider = cls.env["payment.provider"].sudo().create({
            "name": "Minimum Price Provider", "code": "none", "state": "test", "is_published": True,
            "company_id": cls.env.company.id, "redirect_form_view_id": redirect_form.id,
            "payment_method_ids": [Command.set(cls.method.ids)],
            "available_currency_ids": [Command.set(cls.env.company.currency_id.ids)],
        })
        cls.method.active = True

    def setUp(self):
        super().setUp()
        if self.env["ir.module.module"]._get("account_payment").state == "installed":
            # No accounting for this provider: the payment is not posted (as in
            # the tests of the payment module); the order is still confirmed
            self.startPatcher(patch(
                "odoo.addons.account_payment.models.payment_transaction.PaymentTransaction._post_process"))
        # The requests reach this shop
        self.website.domain = self.base_url()
        self.authenticate(self.portal.login, self.portal.login)

    def _rpc(self, route, params):
        response = self.opener.post(urljoin(self.base_url(), route), json={
            "id": 0, "jsonrpc": "2.0", "method": "call", "params": params})
        data = response.json()
        if "error" in data:
            return None, data["error"]["data"]["message"]
        return data.get("result"), None

    def _add_to_cart(self):
        self.url_open("/shop")
        _result, error = self._rpc("/shop/cart/add", {
            "product_template_id": self.template.id, "product_id": self.drill.id, "quantity": 1})
        self.assertFalse(error)
        return self.env["sale.order"].search(
            [("website_id", "=", self.website.id), ("partner_id", "=", self.customer.id)], order="id desc", limit=1)

    def _pay(self, order, route):
        result, error = self._rpc(route, {
            "access_token": order._portal_ensure_token(), "provider_id": self.provider.id,
            "payment_method_id": self.method.id, "token_id": None, "flow": "redirect",
            "tokenization_requested": False, "landing_route": "/shop/payment/validate",
            "amount": order.amount_total,
        })
        if error:
            return error
        # The provider tells the payment is done
        transaction = self.env["payment.transaction"].sudo().search([("reference", "=", result["reference"])])
        transaction._set_done()
        transaction._post_process()
        order.invalidate_recordset()
        return None

    def test_the_customer_pays_a_cart_below_the_minimum(self):
        # h4: the cart of the shop, paid online, is confirmed and reviewed
        cart = self._add_to_cart()
        self.assertTrue(cart.min_price_web_checkout)
        self.assertTrue(cart.below_min_price)
        self.assertFalse(self._pay(cart, f"/shop/payment/transaction/{cart.id}"))
        self.assertEqual(cart.state, "sale")
        self.assertEqual(cart.activity_ids.user_id, self.boss)

    def test_a_cart_changed_by_a_seller_is_not_paid(self):
        # h3/h5: a seller moves a low-priced line into the cart; it waits for an approval
        cart = self._add_to_cart()
        quotation = self._order(price=50.0, user=self.seller)
        quotation.order_line.with_user(self.seller).write({"order_id": cart.id})
        self.assertTrue(cart._is_min_price_blocked())
        error = self._pay(cart, f"/shop/payment/transaction/{cart.id}")
        self.assertMessage("olb_sale_min_price_control_website", ORDER_WAITING, error)
        self.assertEqual(cart.state, "draft")
        self.assertFalse(cart.sudo().transaction_ids)
        # Approved, it is paid and confirmed
        cart.with_user(self.boss).action_approve_min_prices()
        self.assertFalse(self._pay(cart, f"/shop/payment/transaction/{cart.id}"))
        self.assertEqual(cart.state, "sale")

    def test_a_blocked_quotation_is_not_paid_from_the_portal(self):
        # /my/orders/<id>/transaction (the module of sales, with any provider)
        quotation = self._order(price=100.0, user=self.seller)
        quotation.write({"require_payment": True, "prepayment_percent": 1.0})
        error = self._pay(quotation, f"/my/orders/{quotation.id}/transaction")
        self.assertMessage("olb_sale_min_price_control", QUOTATION_WAITING, error)
        self.assertFalse(quotation.sudo().transaction_ids)
        page = self.url_open(f"/my/orders/{quotation.id}?access_token={quotation.access_token}")
        self.assertIn("o_min_price_portal_pending", page.text)
        quotation.with_user(self.boss).action_approve_min_prices()
        self.assertFalse(self._pay(quotation, f"/my/orders/{quotation.id}/transaction"))
        self.assertEqual(quotation.state, "sale")
