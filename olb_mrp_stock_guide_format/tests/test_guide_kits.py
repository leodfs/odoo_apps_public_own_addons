import lxml.html

from odoo import Command
from odoo.tests import TransactionCase, tagged

REPORT = "olb_stock_guide_format.report_remission_guide"


@tagged("post_install", "-at_install")
class TestGuideKits(TransactionCase):
    """The remission guide groups the components of a kit under the kit."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env["res.partner"].create({"name": "Guide customer", "lang": "en_US"})
        product = cls.env["product.product"]
        cls.kit = product.create({"name": "Party pack", "type": "consu"})
        cls.cone = product.create({"name": "Cone", "is_storable": True})
        cls.spoon = product.create({"name": "Spoon", "is_storable": True})
        cls.napkin = product.create({"name": "Napkin", "is_storable": True})
        cls.env["mrp.bom"].create(
            {
                "product_tmpl_id": cls.kit.product_tmpl_id.id,
                "type": "phantom",
                "bom_line_ids": [
                    Command.create({"product_id": cls.cone.id, "product_qty": 2}),
                    Command.create({"product_id": cls.spoon.id, "product_qty": 1}),
                ],
            }
        )
        cls.picking_type = cls.env.ref("stock.picking_type_out")
        stock = cls.picking_type.default_location_src_id
        for item in (cls.cone, cls.spoon, cls.napkin):
            cls.env["stock.quant"]._update_available_quantity(item, stock, 50)

    def _delivery(self, lines, boxed=()):
        picking = self.env["stock.picking"].create(
            {
                "partner_id": self.partner.id,
                "picking_type_id": self.picking_type.id,
                "move_ids": [
                    Command.create(
                        {"product_id": product.id,
                         "product_uom_qty": qty, "product_uom": product.uom_id.id}
                    )
                    for product, qty in lines
                ],
            }
        )
        picking.action_confirm()
        picking.action_assign()
        if boxed:
            box = self.env["stock.package"].create({"name": "BOX-1"})
            picking.move_line_ids.filtered(lambda line: line.product_id in boxed).result_package_id = box
        picking.move_ids.picked = True
        picking.button_validate()
        self.assertEqual(picking.state, "done")
        return picking

    def _rows(self, picking):
        html = self.env["ir.actions.report"]._render_qweb_html(REPORT, picking.ids)[0]
        root = lxml.html.fromstring(html.decode() if isinstance(html, bytes) else html)
        return [
            " ".join(row.text_content().split())
            for row in root.xpath("//tbody/tr")
        ]

    def test_a_kit_and_a_loose_product(self):
        rows = self._rows(self._delivery([(self.kit, 3), (self.napkin, 4)]))
        sections = [row for row in rows if row in ("Party pack", "Products not associated with a kit")]
        self.assertEqual(sections, ["Party pack", "Products not associated with a kit"])
        text = " | ".join(rows)
        for name in ("Cone", "Spoon", "Napkin"):
            self.assertIn(name, text)
        self.assertLess(text.index("Party pack"), text.index("Cone"))
        self.assertLess(text.index("Products not associated"), text.index("Napkin"))

    def test_a_delivery_without_kits_keeps_the_plain_lines(self):
        rows = self._rows(self._delivery([(self.napkin, 4)]))
        self.assertNotIn("Products not associated with a kit", rows)
        self.assertTrue(any("Napkin" in row for row in rows))

    def _quantity(self, rows, name):
        """Units of a product printed on the guide, summed over all its rows."""
        total = 0.0
        for row in rows:
            words = row.split()
            if name in words:
                # 6.00 in English, 6,00 when the tests run in Spanish
                total += float(words[-1].replace(",", "."))
        return total

    def test_a_boxed_kit_is_printed_once(self):
        rows = self._rows(self._delivery([(self.kit, 3), (self.napkin, 4)], boxed=(self.cone, self.spoon)))
        self.assertEqual(self._quantity(rows, "Cone"), 6)
        self.assertEqual(self._quantity(rows, "Spoon"), 3)
        self.assertEqual(self._quantity(rows, "Napkin"), 4)
        self.assertIn("BOX-1", rows)

    def test_a_loose_kit_next_to_a_box_is_printed_once(self):
        rows = self._rows(self._delivery([(self.kit, 3), (self.napkin, 4)], boxed=(self.napkin,)))
        self.assertEqual(self._quantity(rows, "Cone"), 6)
        self.assertEqual(self._quantity(rows, "Spoon"), 3)
        self.assertEqual(self._quantity(rows, "Napkin"), 4)
        self.assertLess(rows.index("Party pack"), [i for i, row in enumerate(rows) if "Cone" in row.split()][0])

    def test_the_kit_name_is_not_repeated_under_its_components(self):
        # a sale procures the kit: Odoo describes each component as "<kit> - 1/2", the section already names the kit
        rule = self.env["stock.rule"]
        warehouse = self.picking_type.warehouse_id
        rule.run([rule.Procurement(
            self.kit, 3, self.kit.uom_id, self.partner.property_stock_customer, "Party pack", "GUIDE-KIT",
            self.env.company, {"warehouse_id": warehouse, "partner_id": self.partner.id})])
        picking = self.env["stock.move"].search([("origin", "=", "GUIDE-KIT")]).picking_id
        self.assertEqual(len(picking), 1)
        self.assertTrue(picking.move_ids[0].description_picking.startswith("Party pack - "))
        picking.action_assign()
        picking.move_ids.picked = True
        picking.button_validate()
        rows = self._rows(picking)
        components = [row for row in rows if row.split(" ", 1)[-1].startswith(("Cone", "Spoon"))]
        self.assertEqual(len(components), 2, rows)
        for row in components:
            self.assertNotIn("Party pack", row)
