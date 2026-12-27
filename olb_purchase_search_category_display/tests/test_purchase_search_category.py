from lxml import etree

from odoo.fields import Command
from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestPurchaseSearchCategory(AccountTestInvoicingCommon):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.company.write({"product_search_show_categ": True, "product_search_by_categ": True})
        brands = cls.env["product.category"].create({"name": "Brands"})
        cls.mobil = cls.env["product.category"].create({"name": "MOBIL", "parent_id": brands.id})
        cls.oil = cls.env["product.product"].create({
            "name": "Engine Oil 20W50", "default_code": "PSC-003", "categ_id": cls.mobil.id,
            "purchase_ok": True, "standard_price": 40.0, "supplier_taxes_id": [Command.clear()],
        })
        cls.env["product.supplierinfo"].create({
            "partner_id": cls.partner_a.id, "product_tmpl_id": cls.oil.product_tmpl_id.id,
            "product_code": "VEND-77", "product_name": "Motor oil 20W50 4L", "price": 40.0,
        })

    def test_the_product_fields_of_the_lines_ask_for_the_category(self):
        arch = etree.fromstring(self.env["purchase.order"].get_view(view_type="form")["arch"])
        fields = arch.xpath(
            "//field[@name='order_line']/*[self::list or self::form]//field[@name='product_id']")
        self.assertEqual(len(fields), 2)
        for field in fields:
            self.assertIn("'show_product_categ': True", field.get("context"))
            self.assertIn("'partner_id'", field.get("context"))
            self.assertIn("'search_category_company_id': parent.company_id", field.get("context"))

    def test_dropdown_by_brand_and_by_vendor_code(self):
        Product = self.env["product.product"].with_context(
            show_product_categ=True, partner_id=self.partner_a.id)
        by_brand = Product.web_name_search("mobil 20w50", {"display_name": {}}, limit=8)
        self.assertEqual([r["id"] for r in by_brand], self.oil.ids)
        # The vendor's name and code, as Odoo shows them, with the tag.
        self.assertEqual(
            by_brand[0]["__formatted_display_name"], "Motor oil 20W50 4L\t--VEND-77-- `MOBIL`")
        by_vendor_code = Product.web_name_search("VEND-77", {"display_name": {}}, limit=8)
        self.assertEqual([r["id"] for r in by_vendor_code], self.oil.ids)

    def test_line_and_bill_descriptions_keep_the_product_name(self):
        env = self.env(context=dict(self.env.context, show_product_categ=True))
        order = env["purchase.order"].create({
            "partner_id": self.partner_a.id,
            "order_line": [Command.create({"product_id": self.oil.id, "product_qty": 2})],
        })
        self.assertNotIn("MOBIL", order.order_line.name)
        order.button_confirm()
        order.order_line.qty_received = 2
        order.action_create_invoice()
        bill = order.invoice_ids
        self.assertEqual(bill.invoice_line_ids.name, order.order_line.name)
        self.assertNotIn("MOBIL", bill.invoice_line_ids.name)
