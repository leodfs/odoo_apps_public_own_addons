{
    "name": "Product Purchase Cost History - Kardex",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Open the valuation cost after every move from the cost history "
    "of the product",
    "description": """
Product Purchase Cost History - Kardex
======================================

Bridge between *Product Purchase Cost History* and *Stock Product Cost Change
Log*, installed by itself when both are.

The *Cost History* tab of the product tells the acquisition cost (what the
product cost to buy, with taxes) from the valuation cost (what values the
stock). With the kardex layers, its *Valuation History* button opens every
layer of the product with the cost it left (the running average cost of
Odoo, with its receipts, deliveries, bills and adjustments), newest first, for
the users allowed to read the kardex layers. *Valuation Cost Changes* opens
the changes of that cost made by hand, as Odoo itself keeps them (for the
inventory managers): the cost history does not record them again.
""",
    "category": "Inventory/Purchase",
    "depends": [
        # Olbrix
        "olb_product_purchase_cost_history",
        # Olbrix
        "olb_stock_product_cost_change_log",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "views/product_views.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
