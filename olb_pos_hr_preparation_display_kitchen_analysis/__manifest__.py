{
    "name": "POS Preparation Display Kitchen Analysis HR",
    "version": "18.0.1.0.1",
    "category": "Sales/Point of Sale",
    "summary": "Backend menus and views to analyze kitchen preparation orders and stages with HR information",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "depends": [
        # Odoo enterprise
        "pos_hr_preparation_display",
        # Addons Olbrix
        "olb_pos_preparation_display_kitchen_analysis",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "views/kitchen_analysis_views.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": False,
    "license": "LGPL-3",
}
