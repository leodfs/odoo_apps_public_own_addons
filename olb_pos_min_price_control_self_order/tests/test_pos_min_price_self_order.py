import json
from uuid import uuid4

from odoo.tests import tagged

from odoo.addons.olb_pos_min_price_control.models.pos_order import VALIDATING_KEY

from odoo.addons.olb_pos_min_price_control.tests.test_pos_min_price import _setup_margins
from odoo.addons.pos_self_order.tests.self_order_common_test import SelfOrderCommonTest


@tagged("post_install", "-at_install")
class TestPosMinPriceSelfOrder(SelfOrderCommonTest):

    def _load_self_data(self):
        """What the mobile menu loads, as a visitor who did not sign in."""
        self.pos_config.self_ordering_mode = "mobile"
        self.pos_config.with_user(self.pos_user).open_ui()
        self.pos_config.current_session_id.set_opening_control(0, "")
        response = self.url_open(
            f"/pos-self/data/{self.pos_config.id}",
            data=json.dumps({"jsonrpc": "2.0", "params": {"access_token": self.pos_config.access_token}}),
            headers={"Content-Type": "application/json"},
        )
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertNotIn("error", body, body.get("error"))
        return body["result"]

    def test_the_kiosk_does_not_load_the_minimum_prices(self):
        template = self.cola.product_tmpl_id
        _setup_margins(self.env, self.env.company, template, cost=1.0)
        # The registers of the company load it
        self.assertIn("pos_min_prices", template._load_pos_data_fields(self.pos_config))
        self.assertTrue(template.pos_min_prices)
        data = self._load_self_data()
        products = data["product.template"]
        self.assertIn(template.id, [product["id"] for product in products])
        for product in products:
            self.assertNotIn("pos_min_prices", product)
        self.assertNotIn("pos_min_prices", json.dumps(data))

    def test_an_order_of_the_customer_below_the_minimum_is_paid_and_reviewed(self):
        # I-C (h6 / s_pos2): the price comes from the server; the cashier pays
        # it at the counter, never refused, always marked and reviewed
        template = self.cola.product_tmpl_id
        _setup_margins(self.env, self.env.company, template, cost=10.0)
        template.list_price = 2.0  # a sales price below the minimum, set by hand
        self.env.company.min_price_mode = "blocking"
        self.pos_config.write({
            "self_ordering_mode": "kiosk", "available_preset_ids": [(5, 0)], "use_presets": False,
            "min_price_responsible_id": self.pos_admin.id})
        self.pos_config.with_user(self.pos_user).open_ui()
        session = self.pos_config.current_session_id
        session.set_opening_control(0, "")
        response = self.url_open(
            "/pos-self-order/process-order/kiosk",
            headers={"Content-Type": "application/json"},
            data=json.dumps({"jsonrpc": "2.0", "method": "call", "id": str(uuid4()), "params": {
                "access_token": self.pos_config.access_token, "table_identifier": None,
                "order": {
                    "id": None, "session_id": session.id, "state": "draft", "preset_id": False,
                    "amount_total": 0, "amount_tax": 0, "amount_paid": 0, "amount_return": 0,
                    "uuid": str(uuid4()),
                    "lines": [[0, 0, {
                        "uuid": str(uuid4()), "product_id": self.cola.id, "qty": 1,
                        "price_unit": 0.01, "price_subtotal": 0.01, "price_subtotal_incl": 0.01}]],
                },
            }}),
        )
        result = response.json()
        self.assertNotIn("error", result, result.get("error"))
        order = self.env["pos.order"].browse(result["result"]["pos.order"][0]["id"])
        self.assertEqual(order.source, "kiosk")
        self.assertTrue(order._get_min_price_issues())
        # Paid at the register, as the one the cashier is validating
        self.env["pos.payment"].create({
            "pos_order_id": order.id, "amount": order.amount_total,
            "payment_method_id": self.pos_config.payment_method_ids[:1].id})
        order.amount_paid = order.amount_total
        order.with_user(self.pos_user).with_context(**{VALIDATING_KEY: order.uuid}).action_pos_order_paid()
        self.assertEqual(order.state, "paid")
        self.assertTrue(order.below_min_price)
        self.assertEqual(order.activity_ids.user_id, self.pos_admin)
