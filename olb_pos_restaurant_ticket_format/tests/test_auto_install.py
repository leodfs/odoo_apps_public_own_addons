from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestAutoInstall(TransactionCase):

    def test_the_module_installs_itself_with_its_dependencies(self):
        module = self.env["ir.module.module"].search([("name", "=", "olb_pos_restaurant_ticket_format")])
        self.assertTrue(module.auto_install)
        self.assertEqual(
            set(module.dependencies_id.filtered("auto_install_required").mapped("name")),
            {"pos_restaurant", "olb_pos_ticket_format"},
        )
