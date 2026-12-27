{
    "name": "Sale Minimum Price Control - Line Pricelist",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "The minimum price of a line priced with its own pricelist "
    "comes from the margin level of that pricelist",
    "description": """
Sale Minimum Price Control - Line Pricelist
===========================================

Installed by itself with *Sale Minimum Price Control* and *Sale Order Line
Pricelist*. A line priced with a pricelist of its own takes the minimum price
of the margin level of that pricelist (or of the sales price level when it has
none), not the one of the pricelist of the order, and changing the pricelist
of the line updates its minimum at once.
""",
    "category": "Sales/Sales",
    "depends": [
        # Olbrix
        "olb_sale_min_price_control",
        "olb_sale_order_line_pricelist",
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
