{
    "name": "Base Multi Records Report",
    "version": "19.0.1.0.1",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Print the selected records of specific PDF reports as one "
    "single consolidated document",
    "description": """
Consolidated PDF Reports for Multiple Records
=============================================

When several records are printed at once, Odoo generates one document per
record and merges them into a single PDF file. Each record starts on a new
page, repeats its own header and footer and, when the report stores its
PDF, gets its own attachment.

Some reports are meant to be consolidated instead: a summary, a list or a
ticket that must present all the selected records together, in a single
document. This module lets other modules declare such reports so that:

* All the selected records are rendered together, in one single document,
  sorted in a consistent order.
* The report template receives every selected record at once, so it can
  show them as a continuous list and compute global totals.
* The consolidated document is linked to the first record, so reports that
  save their PDF as an attachment keep working.

All the other reports keep the standard Odoo behaviour. This module does not
change any report by itself; it is a dependency of other modules.
""",
    "category": "Technical",
    "depends": [
        # Odoo Community
        "base",
    ],
    "module_type": "official",
    "application": False,
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "installable": True,
    "auto_install": False,
    "license": "LGPL-3",
    "currency": "USD",
    # Reference price
    "price": 0.00,
}
