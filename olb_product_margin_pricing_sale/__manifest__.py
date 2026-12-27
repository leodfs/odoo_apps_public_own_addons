{
    "name": "Product Margin Pricing - Sales",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Margin levels and product margins in the Sales menus",
    "description": """
Product Margin Pricing - Sales
==============================

Installed by itself with *Sales* and *Product Margin Pricing*. It adds the
margin levels to the configuration of Sales and the product margins to its
product menu, for the users who manage the margins and the ones who may see
the costs.
""",
    "category": "Sales/Sales",
    "depends": [
        # Odoo Community
        "sale",
        # Olbrix
        "olb_product_margin_pricing",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "views/menus.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
