from odoo.tests import tagged

from odoo.addons.pos_enterprise.tests.test_frontend import TestPreparationDisplayHttpCommon


@tagged("post_install", "-at_install")
class TestTimeFilter(TestPreparationDisplayHttpCommon):
    """The time filter of the kitchen screen speaks the language of its user."""

    def test_the_time_filter_is_in_spanish(self):
        self.env["res.lang"]._activate_lang("es_PE")
        self.pos_user.lang = "es_PE"
        self.start_pdis_tour("olb_pos_preparation_display_translation_fix.TimeFilterTour")
