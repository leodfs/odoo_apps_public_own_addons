{
    "name": "POS Restaurant Translation Fix",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Restaurant texts that Odoo 19 leaves in English, in the language of the cashier",
    "description": """
POS Restaurant Translation Fix
==============================

The restaurant part of *POS Translation Fix*. It installs by itself when both
the restaurant and *POS Translation Fix* are installed.

* **Bill splitting**: the button that goes back from the bill splitting
  screen is translated.

* **Kitchen tickets**: the number of guests printed on the ticket for the
  kitchen is labelled in the language of the point of sale.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "pos_restaurant",
        # Olbrix
        "olb_pos_translation_fix",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "olb_pos_restaurant_translation_fix/static/src/**/*",
        ],
        "web.assets_tests": [
            "olb_pos_restaurant_translation_fix/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
