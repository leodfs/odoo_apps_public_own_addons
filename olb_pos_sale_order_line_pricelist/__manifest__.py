{
    "name": "POS Sale Order Line Pricelist",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "The sales analysis groups the point of sale lines by their "
    "pricelist too",
    "description": """
POS Sale Order Line Pricelist
=============================

Installed by itself with *Sale Order Line Pricelist*, *POS Order Line
Pricelist* and the link between Sales and the point of sale.

* **One analysis**: *Line Pricelist* in *Sales > Reporting* also gives the
  pricelist of each line sold at the register (its own, or the one of its
  order), next to the lines of quotations and sales orders.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "pos_sale",
        # Olbrix
        "olb_sale_order_line_pricelist",
        # Olbrix
        "olb_pos_order_line_pricelist",
    ],
    "module_type": "official",
    "application": False,
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
