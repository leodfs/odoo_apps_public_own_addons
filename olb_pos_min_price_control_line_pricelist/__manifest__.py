{
    "name": "POS Minimum Price Control - Line Pricelist",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "At the register, the minimum price of a line priced with its own "
    "pricelist comes from the margin level of that pricelist",
    "description": """
POS Minimum Price Control - Line Pricelist
==========================================

Installed by itself with *POS Minimum Price Control* and *POS Order Line
Pricelist*. A line the cashier prices with a pricelist of its own (and the
items of a combo priced that way) takes the minimum price of the margin level
of that pricelist, or of the sales price level when it has none, not the one
of the pricelist of the order: at the register (the line in red, the warning
and the dialog when paying) and on the server, the same way.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Olbrix
        "olb_pos_min_price_control",
        "olb_pos_order_line_pricelist",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "olb_pos_min_price_control_line_pricelist/static/src/**/*",
        ],
        "web.assets_tests": [
            "olb_pos_min_price_control_line_pricelist/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
