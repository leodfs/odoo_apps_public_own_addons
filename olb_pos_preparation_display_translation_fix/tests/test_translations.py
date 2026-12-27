from odoo.tests import TransactionCase, tagged
from odoo.tools.misc import file_open
from odoo.tools.translate import PoFileReader, TranslationModuleReader

TERMS = {"Now", "Today", "Tomorrow", "Next days"}


@tagged("post_install", "-at_install")
class TestTranslations(TransactionCase):

    def test_the_exporter_finds_every_text(self):
        exported = {
            source
            for module, _type, _name, _res_id, source, _value, _comments
            in TranslationModuleReader(self.env.cr, modules=["olb_pos_preparation_display_translation_fix"])
            if module == "olb_pos_preparation_display_translation_fix"
        }
        self.assertEqual(exported, TERMS)

    def test_every_spanish_file_translates_every_text(self):
        for lang in ("es", "es_419", "es_PE"):
            with self.subTest(lang=lang), file_open(
                f"olb_pos_preparation_display_translation_fix/i18n/{lang}.po", "rb"
            ) as po:
                translated = {entry["src"] for entry in PoFileReader(po) if entry["value"]}
                self.assertFalse(TERMS - translated)
