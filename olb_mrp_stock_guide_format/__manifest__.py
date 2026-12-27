{
    "name": "MRP Stock Guide Format",
    "version": "19.0.1.0.2",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Kits on the remission guide: components grouped under their "
    "kit",
    "description": """
MRP Stock Guide Format
======================

A kit is delivered as its components, and the remission guide of
*Stock Guide Format* lists them one by one, without the kit they belong to.
This module brings to the guide what Odoo does on its delivery slip.

* **Kit sections**: on the printed guide of a transfer, the components of
  each kit are grouped under a line with the name of the kit, with their lot
  or serial number when the guide shows them.

* **Other products**: the products that are not part of a kit follow under
  *Products not associated with a kit*, and inside the package sections when
  the transfer uses packages.

It is free. Download it next to *Stock Guide Format* (it is not downloaded
with it): it installs itself when *Manufacturing* and *Stock Guide Format* are
both installed. A database that already had both gets it with the upgrade of
*Stock Guide Format* to 19.0.1.1.1.
""",
    "category": "Manufacturing/Manufacturing",
    "depends": [
        # Odoo Community
        "mrp",
        # Olbrix
        "olb_stock_guide_format",
    ],
    "data": [
        "reports/ir_actions_report_templates.xml",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
    "currency": "USD",
    # Reference price
    "price": 0.00,
}
