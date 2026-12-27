from lxml import etree

from odoo.fields import Command
from odoo.tests import HttpCase, tagged

from odoo.addons.sale.tests.common import TestSaleCommon


class SearchCategoryData:

    @classmethod
    def _create_search_category_data(cls, env):
        env.company.write({
            "product_search_show_categ": True,
            "product_search_by_categ": True,
            "product_search_categ_level": "leaf",
        })
        Category = env["product.category"]
        lubricants = Category.create({"name": "Lubricants"})
        cls.castrol = Category.create({"name": "CASTROL", "parent_id": lubricants.id})
        cls.mobil = Category.create({"name": "MOBIL", "parent_id": lubricants.id})
        Template = env["product.template"]
        cls.oil_castrol = Template.create({
            "name": "Engine Oil 20W50", "default_code": "PSC-001", "categ_id": cls.castrol.id,
            "list_price": 50.0, "taxes_id": [Command.clear()],
        })
        cls.oil_mobil = Template.create({
            "name": "Engine Oil 20W50", "default_code": "PSC-003", "categ_id": cls.mobil.id,
            "list_price": 55.0, "taxes_id": [Command.clear()],
        })


@tagged("post_install", "-at_install")
class TestSaleSearchCategory(TestSaleCommon, SearchCategoryData):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._create_search_category_data(cls.env)

    def _order_form_arch(self):
        arch = self.env["sale.order"].get_view(view_type="form")["arch"]
        return etree.fromstring(arch)

    def test_the_product_fields_of_the_lines_ask_for_the_category(self):
        arch = self._order_form_arch()
        fields = arch.xpath(
            "//field[@name='order_line']/*[self::list or self::form]"
            "//field[@name='product_template_id' or @name='product_id']")
        self.assertEqual(len(fields), 3)
        for field in fields:
            context = field.get("context")
            self.assertIn("'show_product_categ': True", context)
            self.assertIn("'search_category_company_id': parent.company_id", context)
            # The context of Odoo is kept.
            self.assertIn("'partner_id': parent.partner_id", context)

    def test_the_other_fields_are_not_changed(self):
        arch = self._order_form_arch()
        for field in arch.xpath("//field[@name='partner_id' or @name='pricelist_id']"):
            self.assertNotIn("show_product_categ", field.get("context") or "")

    def test_line_and_invoice_descriptions_keep_the_product_name(self):
        # Even with the key in the context of the whole flow (order, line,
        # confirmation, invoice and posting), the descriptions are Odoo's.
        env = self.env(context=dict(self.env.context, show_product_categ=True))
        order = env["sale.order"].create({
            "partner_id": self.partner_a.id,
            "order_line": [Command.create({"product_id": self.oil_mobil.product_variant_id.id})],
        })
        line = order.order_line
        self.assertEqual(line.name, "[PSC-003] Engine Oil 20W50")
        self.assertNotIn("MOBIL", line.name)
        order.action_confirm()
        invoice = order._create_invoices()
        self.assertEqual(invoice.invoice_line_ids.name, "[PSC-003] Engine Oil 20W50")
        invoice.action_post()
        self.assertEqual(invoice.invoice_line_ids.name, "[PSC-003] Engine Oil 20W50")

    def test_the_line_dropdown_finds_by_brand(self):
        # What the product column of the line asks to the server.
        context = {"partner_id": self.partner_a.id, "show_product_categ": True}
        result = self.env["product.template"].with_context(**context).web_name_search(
            "mobil 20w50", {"display_name": {}}, limit=8)
        self.assertEqual([r["id"] for r in result], self.oil_mobil.ids)
        self.assertEqual(
            result[0]["__formatted_display_name"], "Engine Oil 20W50\t--PSC-003-- `MOBIL`")

    def test_the_options_of_the_company_of_the_order(self):
        other = self.env["res.company"].create({
            "name": "PSC Order Company", "product_search_show_categ": False,
            "product_search_by_categ": False,
        })
        self.env.user.company_ids |= other
        context = {"partner_id": self.partner_a.id, "show_product_categ": True,
                   "search_category_company_id": other.id}
        Template = self.env["product.template"].with_context(**context)
        self.assertFalse(Template.web_name_search("mobil 20w50", {"display_name": {}}, limit=8))
        result = Template.web_name_search("20w50", {"display_name": {}}, limit=8)
        self.assertEqual(
            {r["__formatted_display_name"] for r in result if r["id"] == self.oil_mobil.id},
            {"Engine Oil 20W50\t--PSC-003--"})


@tagged("post_install", "-at_install")
class TestSaleSearchCategoryTour(HttpCase, SearchCategoryData):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["res.lang"]._activate_lang("en_US")
        cls.env.ref("base.user_admin").lang = "en_US"
        cls._create_search_category_data(cls.env)
        cls.customer = cls.env["res.partner"].create({"name": "PSC Tour Customer"})

    def test_the_dropdown_shows_and_finds_the_brand(self):
        self.start_tour("/odoo/sales/new", "olb_sale_search_category_display.SearchTour", login="admin")
        order = self.env["sale.order"].search([("partner_id", "=", self.customer.id)])
        self.assertEqual(order.order_line.product_id, self.oil_mobil.product_variant_id)
        self.assertEqual(order.order_line.name, "[PSC-003] Engine Oil 20W50")
