from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestTranslations(TransactionCase):

    def test_the_employee_filter_is_english_and_translated_into_spanish(self):
        module = "olb_pos_hr_preparation_display_kitchen_analysis"
        self.env["res.lang"]._activate_lang("es_419")
        self.env["ir.module.module"]._load_module_terms([module], ["es_419"], overwrite=True)
        view = self.env.ref(f"{module}.view_pos_pdis_order_search")
        self.assertIn('string="Employee"', view.with_context(lang="en_US").arch_db)
        self.assertIn('string="Empleado"', view.with_context(lang="es_419").arch_db)
