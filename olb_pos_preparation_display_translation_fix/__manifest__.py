{
    "name": "POS Preparation Display Translation Fix",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Preparation display texts that Odoo 19 leaves in English, in the language of the user",
    "description": """
POS Preparation Display Translation Fix
=======================================

The kitchen screen of Odoo 19 (preparation display) writes some of its texts
inside code, where its translations never reach. It installs by itself when
both the preparation display and *POS Translation Fix* are installed.

* **Time filter**: *Now*, *Today*, *Tomorrow* and *Next days* are shown in
  the language of the user of the screen.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Enterprise
        "pos_enterprise",
        # Olbrix
        "olb_pos_translation_fix",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "pos_preparation_display.assets": [
            "olb_pos_preparation_display_translation_fix/static/src/**/*",
        ],
        "pos_preparation_display.assets_tour_tests": [
            "olb_pos_preparation_display_translation_fix/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
