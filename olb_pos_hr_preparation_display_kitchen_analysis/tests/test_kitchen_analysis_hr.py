from odoo import Command
from odoo.tests import HttpCase, tagged

from odoo.addons.olb_pos_hr_preparation_display_kitchen_analysis.hooks import post_init_hook
from odoo.addons.olb_pos_preparation_display_kitchen_analysis.tests.test_kitchen_analysis import (
    KitchenAnalysisCommon,
)


@tagged("post_install", "-at_install")
class TestKitchenAnalysisHr(KitchenAnalysisCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.ana, cls.luis = cls.env["hr.employee"].sudo().create(
            [{"name": "Ana Cashier"}, {"name": "Luis Waiter"}]
        )

    def test_kitchen_order_keeps_the_employee_who_sent_it(self):
        order = self._send_to_kitchen([(self.pizza, 1)])
        self.assertFalse(self._prep_orders(order).employee_id)

        order.employee_id = self.ana
        order.lines[0].qty = 2
        self.env["pos.prep.order"].process_order(order.id)
        # Another cashier takes the order in the same transaction, before
        # anything reads the kitchen order: what was sent keeps its employee
        order.employee_id = self.luis
        order.lines[0].qty = 3
        self.env["pos.prep.order"].process_order(order.id)
        first, second, third = self._prep_orders(order).sorted("id")
        self.assertFalse(first.employee_id)
        self.assertEqual(second.employee_id, self.ana)
        self.assertEqual(third.employee_id, self.luis)

        groups = dict(
            self.env["pos.prep.order"]._read_group(
                [("pos_order_id", "=", order.id)], ["employee_id"], ["__count"]
            )
        )
        self.assertEqual(groups, {self.ana: 1, self.luis: 1, self.env["hr.employee"]: 1})
        self.assertNotIn(
            "employee_id",
            self.env["pos.prep.order"]._load_pos_preparation_data_fields(),
        )

    def test_stage_history_keeps_the_employee(self):
        order = self._send_to_kitchen([(self.pizza, 1)])
        order.employee_id = self.ana
        order.lines[0].qty = 2
        self.env["pos.prep.order"].process_order(order.id)
        prep_order = self._prep_orders(order).sorted("id")[-1]
        History = self.env["pos.prep.stage.history"]
        entries = History.search([("prep_order_id", "=", prep_order.id)])
        self.assertEqual(entries.employee_id, self.ana)
        groups = dict(History._read_group(
            [("pos_order_id", "=", order.id)], ["employee_id"], ["__count"]
        ))
        self.assertEqual(groups, {self.ana: 1, self.env["hr.employee"]: 1})
        # The daily clean-up deletes the kitchen order: the employee stays
        prep_order.unlink()
        self.assertEqual(entries.employee_id, self.ana)

        # History written before this module: the hook fills it
        other = self._prep_orders(self._send_to_kitchen([(self.pizza, 1)]))
        other.employee_id = self.luis
        written = History.search([("prep_order_id", "=", other.id)])
        written.sudo().employee_id = False
        post_init_hook(self.env)
        self.assertEqual(written.employee_id, self.luis)
        arch = History.get_views([(False, "search")])["views"]["search"]["arch"]
        self.assertIn('name="group_by_employee"', arch)

    def test_search_view_groups_by_employee(self):
        arch = self.env["pos.prep.order"].get_views([(False, "search")])["views"][
            "search"
        ]["arch"]
        self.assertIn('name="group_by_employee"', arch)
        self.assertIn('name="employee_id"', arch)


@tagged("post_install", "-at_install")
class TestKitchenAnalysisHrUi(HttpCase):

    def test_kitchen_menus_tour(self):
        env = self.env
        config = env["pos.config"].create({"name": "Shop"})
        pizza_categ, drink_categ = env["pos.category"].create(
            [{"name": "Pizzas"}, {"name": "Drinks"}]
        )
        pizza, drink = env["product.product"].create([
            {"name": "Pizza", "available_in_pos": True, "list_price": 30,
             "pos_categ_ids": [Command.set(pizza_categ.ids)]},
            {"name": "Lemonade", "available_in_pos": True, "list_price": 8,
             "pos_categ_ids": [Command.set(drink_categ.ids)]},
        ])
        oven, bar = env["pos.prep.display"].create([
            {"name": name, "pos_config_ids": [Command.link(config.id)],
             "category_ids": [Command.link(categ.id)],
             "stage_ids": [
                 Command.clear(),
                 Command.create({"name": "Preparing", "sequence": 1}),
                 Command.create({"name": "Delivered", "sequence": 2}),
             ]}
            for name, categ in (("Oven", pizza_categ), ("Bar", drink_categ))
        ])
        ana, luis = env["hr.employee"].create(
            [{"name": "Ana Cashier"}, {"name": "Luis Waiter"}]
        )
        config.open_ui()
        session = config.current_session_id
        for employee, products in (
            (ana, [pizza, drink]), (ana, [pizza]), (luis, [pizza]),
        ):
            order = env["pos.order"].create({
                "session_id": session.id,
                "employee_id": employee.id,
                "amount_total": 0, "amount_tax": 0,
                "amount_paid": 0, "amount_return": 0,
                "lines": [Command.create({
                    "product_id": product.id, "qty": 1, "price_unit": 1,
                    "price_subtotal": 1, "price_subtotal_incl": 1,
                }) for product in products],
            })
            env["pos.prep.order"].process_order(order.id)
        # The bar delivers the lemonade
        state = env["pos.prep.state"].search([("prep_display_id", "=", bar.id)])
        state.change_state_stage({str(state.id): bar.stage_ids[-1].id}, bar.id)
        state.change_state_status({str(state.id): False}, bar.id)
        self.assertTrue(state.done)
        self.assertEqual(len(oven.stage_ids), 2)
        self.start_tour(
            "/odoo", "pos_kitchen_analysis_tour", login="admin")
