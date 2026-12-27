{
    "name": "POS Order Line Pricelist Channel",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "A pricelist that sells only its products is offered on a line "
    "only for the products it sells",
    "description": """
POS Order Line Pricelist Channel
================================

Installed by itself with *POS Order Line Pricelist* and *POS Pricelist
Channel*.

* **Only what the pricelist sells**: in a point of sale that sells only what
  the pricelist allows, a pricelist marked *Only Sell Its Products* is
  offered as the pricelist of a line only when one of its rules in force
  reaches the product of the line (by variant, product, category or a global
  rule), at the register and offline.

* **Checked on the server**: a line that arrives with such a pricelist for a
  product it does not sell keeps its price, which is already charged, loses
  the pricelist, and the order says so in its history.

* **The order still decides**: the pricelist of the order keeps deciding which
  products and payment methods the order may have; the pricelist of a line
  only prices it.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Olbrix
        "olb_pos_order_line_pricelist",
        "olb_pos_pricelist_channel",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "olb_pos_order_line_pricelist_channel/static/src/**/*",
        ],
        # Files in static/tests/tours are loaded by the browser tests.
        "web.assets_tests": [
            "olb_pos_order_line_pricelist_channel/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
