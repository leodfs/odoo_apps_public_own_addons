{
    "name": "POS Order Line Pricelist Employee Access",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Only the employees with the Change Price access choose the "
    "pricelist of a line",
    "description": """
POS Order Line Pricelist Employee Access
========================================

Installed by itself with *POS Order Line Pricelist* and *POS Employee
Access*.

* **One access for prices**: a cashier without the *Change Price* access does
  not change the price of a line by its pricelist either: the *Line
  Pricelist* button is gone and adding a product does not ask for it.

* **Checked on the server**: a line chosen by such a cashier (an order made
  offline before the access changed, a crafted call) keeps its price, loses
  the pricelist, and the order says so in its history. Refunds keep the
  pricelist of the line they give back.

* **On top of the other rules**: the access only narrows who chooses; with
  *Only Managers Change the Pricelist of a Line* or *Price Control*, the
  cashier must also be one of those who may.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Olbrix
        "olb_pos_order_line_pricelist",
        "olb_pos_employee_access",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "olb_pos_order_line_pricelist_employee_access/static/src/**/*",
        ],
        # Files in static/tests/tours are loaded by the browser tests.
        "web.assets_tests": [
            "olb_pos_order_line_pricelist_employee_access/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
