{
    "name": "POS Preparation Display Kitchen Analysis HR",
    "version": "19.0.1.1.2",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Backend menus and views to analyze kitchen preparation orders "
    "and stages with HR information",
    "description": """
POS Preparation Display Kitchen Analysis HR
===========================================

With employee login at the point of sale, the kitchen analysis also tells who
sent each order to the kitchen.

* **Responsible employee**: each kitchen order keeps the employee of the
  point of sale order when it reached the preparation display; a later change
  of cashier on the order does not change it.

* **Analysis by employee**: *Point of Sale > Orders > Kitchen > Kitchen
  Orders* shows the employee in the list and in the form, lets you search by
  employee and groups the orders by employee.

* **Time per stage by employee**: the *Stage History* and the *Average Time
  per Stage* keep the employee of each kitchen order, also after Odoo deletes
  the order, to search and group by employee.

It installs itself when *Point of Sale - HR* and *POS Preparation Display
Kitchen Analysis* are both installed.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "pos_hr",
        # Olbrix
        "olb_pos_preparation_display_kitchen_analysis",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "views/kitchen_analysis_views.xml",
    ],
    "assets": {
        "web.assets_tests": [
            "olb_pos_hr_preparation_display_kitchen_analysis/static/tests/tours/**/*",
        ],
    },
    "post_init_hook": "post_init_hook",
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
