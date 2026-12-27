from odoo.tests import tagged

from odoo.addons.pos_restaurant.tests.test_frontend import TestFrontendCommon


@tagged("post_install", "-at_install")
class TestRemoveFloor(TestFrontendCommon):
    """Removing a floor asks for confirmation in the language of the manager."""

    def test_the_title_is_in_spanish(self):
        self.env["res.lang"]._activate_lang("es_PE")
        self.pos_admin.lang = "es_PE"
        self.pos_config.with_user(self.pos_admin).open_ui()
        self.start_pos_tour("olb_pos_restaurant_translation_fix.RemoveFloorTour", login="pos_admin")
        self.assertTrue(self.pos_config.floor_ids.filtered(lambda floor: floor.name == "Main Floor").active)
