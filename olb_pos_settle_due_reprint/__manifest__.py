{
    "name": "POS Settle Due Reprint",
    "version": "19.0.1.0.2",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Reprint the receipt of point of sale orders without product lines",
    "description": """
POS Settle Due Reprint
======================

In 19.0 a settlement or a deposit creates its lines, so the order list
reprints it natively. The settlements and deposits made in 18.0 have no
product lines, so after the upgrade the order list shows the placeholder
instead of the order and their receipt cannot be printed again.

* **In the order list**: Odoo dates each paid order by its last line, so an
  order without lines from a previous session never reaches the order list
  of the point of sale (*Orders*, filter *Paid*). It is listed again, and
  found by its reference or customer.

* **The order, not the placeholder**: selected, a paid order without
  product lines shows its customer, its reference and the amount paid.

* **Print Receipt and Details**: the same buttons as any other paid order,
  to print the receipt again or open the order with its payments. The list
  shows the amount paid instead of a total of zero.

* **Only paid orders**: an order still in progress keeps the native
  placeholder.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Enterprise
        "pos_settle_due",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "olb_pos_settle_due_reprint/static/src/**/*",
        ],
        "web.assets_tests": [
            "olb_pos_settle_due_reprint/static/tests/tours/**/*",
        ],
    },
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": False,
    "license": "LGPL-3",
}
