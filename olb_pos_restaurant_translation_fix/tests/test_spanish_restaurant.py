from odoo.tests import tagged

from odoo.addons.pos_restaurant.tests.test_frontend import TestFrontendCommon


@tagged("post_install", "-at_install")
class TestSpanishRestaurant(TestFrontendCommon):
    """The restaurant texts Odoo 19 leaves in English come out in the language of the waiter."""

    def test_the_texts_are_in_spanish(self):
        self.env["res.lang"]._activate_lang("es_PE")
        self.pos_user.lang = "es_PE"
        self.pos_config.with_user(self.pos_user).open_ui()
        self.start_pos_tour("olb_pos_restaurant_translation_fix.SpanishRestaurantTour")
