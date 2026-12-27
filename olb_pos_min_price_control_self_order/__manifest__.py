{
    "name": "POS Minimum Price Control - Self-Order",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Keeps the minimum prices of the products out of the kiosk and "
    "the mobile menu of the point of sale",
    "description": """
POS Minimum Price Control - Self-Order
======================================

Installed by itself with *POS Minimum Price Control* and the self-order of the
point of sale (*pos_self_order*). The kiosk and the mobile menu load the
products without signing in: this module leaves the minimum prices out of
what they load, so customers and visitors never see them. The registers of
the company still load them.

Orders of the kiosk and the mobile menu are priced by the server: they are
never refused, neither at the register nor by the server, whoever pays them,
and an order below the minimum is always marked and its review scheduled for
the responsible of the point of sale.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "pos_self_order",
        # Olbrix
        "olb_pos_min_price_control",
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
