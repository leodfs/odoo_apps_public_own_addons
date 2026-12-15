{
    "name": "MRP Production Bulk Confirm",
    "version": "19.0.1.0.2",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Confirm and plan several manufacturing orders at once",
    "description": """
MRP Production Bulk Confirm
===========================

Confirming and planning the orders of the day one by one takes a click per
order. This module does it for a selection.

* **Action**: in *Manufacturing > Operations > Manufacturing Orders*, select
  the orders and click the check button *Confirm and plan* above the list (or
  use *Actions > Mass validation of manufacturing orders*). Every draft order
  is confirmed and its work orders are planned; orders that are not drafts are
  left as they are.

* **Result at a glance**: a notification says how many orders were
  confirmed, how many failed and which ones, and how many were not drafts.

* **One order does not stop the others**: an order that cannot be confirmed
  stays in draft with the reason in its chatter, nothing it started to write
  is kept, and the rest of the selection goes on. Each confirmed order says
  so in its chatter.
""",
    "category": "Manufacturing/Manufacturing",
    "depends": [
        # Odoo Community
        "mrp",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "data/mrp_bulk_confirm_server_action.xml",
        "views/mrp_production_views.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": False,
    "license": "LGPL-3",
}
