from uuid import uuid4

from odoo import fields
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.test_frontend import TestPointOfSaleHttpCommon


@tagged("post_install", "-at_install")
class TestSettleDueReprint(TestPointOfSaleHttpCommon):

    def _line_less_paid_order(self, partner, amount):
        """A paid order without product lines, as a settlement made in 18.0."""
        session = self.main_pos_config.current_session_id
        order = self.env["pos.order"].create({
            "session_id": session.id,
            "partner_id": partner.id,
            "amount_tax": 0.0,
            "amount_total": 0.0,
            "amount_paid": amount,
            "amount_return": 0.0,
            "date_order": fields.Datetime.now(),
            "uuid": str(uuid4()),
            "pos_reference": "Order 00042-001-0001",
        })
        order.add_payment({
            "pos_order_id": order.id,
            "amount": amount,
            "payment_method_id": self.main_pos_config.payment_method_ids.filtered("is_cash_count")[:1].id,
        })
        order.state = "paid"
        return order

    def test_reprint_a_line_less_order(self):
        self.main_pos_config.with_user(self.pos_user).open_ui()
        partner = self.env["res.partner"].create({"name": "Settled Customer"})
        order = self._line_less_paid_order(partner, 50.0)
        self.assertFalse(order.lines)
        self.start_pos_tour("olb_pos_settle_due_reprint.ReprintLineLessOrder", login="pos_user")

    def test_reprint_a_customer_account_settlement(self):
        """Odoo Enterprise records a settlement as +X on the payment method
        and -X on the customer account: the amount paid is zero, the list
        and the panel show the amount settled."""
        customer_account = self.env["pos.payment.method"].create({
            "name": "Customer Account",
            "split_transactions": True,
        })
        self.assertEqual(customer_account.type, "pay_later")
        self.main_pos_config.payment_method_ids |= customer_account
        self.main_pos_config.with_user(self.pos_user).open_ui()
        partner = self.env["res.partner"].create({"name": "Settled Customer"})
        order = self._line_less_paid_order(partner, 50.0)
        order.add_payment({
            "pos_order_id": order.id,
            "amount": -50.0,
            "payment_method_id": customer_account.id,
        })
        order.amount_paid = 0.0
        self.start_pos_tour("olb_pos_settle_due_reprint.ReprintLineLessOrder", login="pos_user")

    def test_the_order_list_finds_line_less_orders(self):
        self.main_pos_config.with_user(self.pos_user).open_ui()
        partner = self.env["res.partner"].create({"name": "Settled Customer"})
        order = self._line_less_paid_order(partner, 50.0)
        result = self.env["pos.order"].with_user(self.pos_user).search_paid_order_ids(
            self.main_pos_config.id, [], 80, 0,
        )
        self.assertIn(order.id, [order_id for order_id, _date in result["ordersInfo"]])
