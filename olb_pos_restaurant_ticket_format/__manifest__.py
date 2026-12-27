{
    "name": "POS Restaurant Ticket Format",
    "version": "19.0.1.0.3",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Table, floor and guests of the restaurant on the invoice "
    "ticket of the point of sale",
    "description": """
POS Restaurant Ticket Format
============================

In a restaurant the invoice ticket of an order paid at the register tells
where and for how many people the order was served, as the receipt of the
point of sale does.

* **Restaurant data on the invoice ticket**: the invoice ticket (*Invoice
  Ticket Format*) of an order of the point of sale shows, after the order
  number, its *Number of guests*, its *Floor* and its *Table*. Each line only
  appears when the order has that data, so orders without table (direct
  sales) only show their guests.

It installs itself when *Restaurant* and *POS Ticket Format* are both
installed.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Odoo Community
        "pos_restaurant",
        # Olbrix
        "olb_pos_ticket_format",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "reports/ir_actions_report_templates.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
