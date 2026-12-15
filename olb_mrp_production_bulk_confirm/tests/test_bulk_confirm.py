from unittest.mock import patch

from odoo import Command
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.mrp.models.mrp_production import MrpProduction


@tagged("post_install", "-at_install")
class TestBulkConfirm(TransactionCase):
    """Server action that confirms and plans several manufacturing orders."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The texts are checked in English, whatever the language of the
        # database the tests run in.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        product = cls.env["product.product"]
        cls.component = product.create({"name": "Sugar", "is_storable": True})
        cls.finished = product.create({"name": "Candy", "is_storable": True})
        workcenter = cls.env["mrp.workcenter"].create({"name": "Kitchen"})
        cls.bom = cls.env["mrp.bom"].create(
            {
                "product_tmpl_id": cls.finished.product_tmpl_id.id,
                "product_qty": 1,
                "bom_line_ids": [
                    Command.create({"product_id": cls.component.id, "product_qty": 1})
                ],
                "operation_ids": [
                    Command.create(
                        {"name": "Cook", "workcenter_id": workcenter.id, "time_cycle": 10}
                    )
                ],
            }
        )
        cls.action = cls.env.ref(
            "olb_mrp_production_bulk_confirm.action_server_mrp_bulk_confirm"
        )

    def _orders(self, count):
        return self.env["mrp.production"].create(
            [
                {"product_id": self.finished.id, "bom_id": self.bom.id, "product_qty": 1}
                for _i in range(count)
            ]
        )

    def _run_action(self, orders):
        self.action.with_context(
            active_model="mrp.production", active_ids=orders.ids, active_id=orders[:1].id
        ).run()

    def test_the_action_confirms_and_plans_the_selected_orders(self):
        orders = self._orders(3)
        self.assertEqual(self.action.binding_model_id.model, "mrp.production")
        self._run_action(orders)
        self.assertEqual(set(orders.mapped("state")), {"confirmed"})
        self.assertTrue(all(order.is_planned for order in orders))
        for order in orders:
            self.assertIn("confirmed and planned in bulk", order.message_ids[:1].body)

    def test_a_failing_order_leaves_nothing_behind(self):
        # The confirmation of the second order writes a lot and then fails.
        # The lot must not stay in the database, the order stays in draft
        # with the error in its chatter, and the other orders go on.
        orders = self._orders(3)
        failing = orders[1]
        native_confirm = MrpProduction.action_confirm

        def action_confirm(productions):
            if failing in productions:
                self.env["stock.lot"].create(
                    {"name": "HALF-WRITTEN", "product_id": self.finished.id}
                )
                raise UserError("Planned failure")
            return native_confirm(productions)

        with patch.object(MrpProduction, "action_confirm", action_confirm):
            orders.action_confirm_and_plan_batch()
        self.assertFalse(self.env["stock.lot"].search([("name", "=", "HALF-WRITTEN")]))
        self.assertEqual(failing.state, "draft")
        self.assertIn("Planned failure", failing.message_ids[:1].body)
        self.assertEqual((orders - failing).mapped("state"), ["confirmed", "confirmed"])

    def test_orders_that_are_not_draft_are_left_alone(self):
        confirmed = self._orders(1)
        confirmed.action_confirm()
        messages = confirmed.message_ids
        confirmed.action_confirm_and_plan_batch()
        self.assertEqual(confirmed.message_ids, messages)
        self.assertFalse(confirmed.is_planned)

    def test_the_result_is_shown_to_the_user(self):
        orders = self._orders(2)
        orders[1].action_confirm()
        result = orders.action_confirm_and_plan_batch()
        self.assertEqual(result["tag"], "display_notification")
        self.assertEqual(result["params"]["type"], "success")
        self.assertEqual(result["params"]["message"], "1 order confirmed and planned, 0 with errors, 1 was not in draft.")

    def test_the_list_offers_the_button(self):
        arch = self.env["mrp.production"].get_view(
            self.env.ref("mrp.mrp_production_tree_view").id, "list")["arch"]
        self.assertIn('name="action_confirm_and_plan_batch"', arch)

    def test_the_plural_is_used_for_several_orders(self):
        orders = self._orders(2)
        result = orders.action_confirm_and_plan_batch()
        self.assertEqual(result["params"]["message"], "2 orders confirmed and planned, 0 with errors, 0 were not in draft.")

    def test_the_texts_are_translated(self):
        # English source texts; a Spanish database keeps its Spanish texts
        # through the translations, also in the chatter.
        self.assertEqual(self.action.name, "Mass validation of manufacturing orders")
        if not self.env["res.lang"].search([("code", "=", "es_419")]):
            return
        self.assertEqual(
            self.action.with_context(lang="es_419").name,
            "Validación masiva de órdenes de fabricación",
        )
        orders = self._orders(1).with_context(lang="es_419")
        orders.action_confirm_and_plan_batch()
        self.assertIn("Orden confirmada y planificada masivamente.", orders.message_ids[:1].body)
