{
    "name": "Stock Audit Circuit",
    "version": "19.0.1.2.4",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Checks that what was bought and what entered the stock come "
    "to the same figure, one circuit at a time",
    "description": """
Stock Audit Circuit
===================

In a chart of accounts that keeps a perpetual inventory, a purchase is written
twice: once as what was bought and once as the change it made to the stock. If
everything that came in has its invoice and everything invoiced came in, the
two add up to nothing. What is left over is the question a close has to answer.

The number on its own is useless, and that is what this module is about.

* **Where to set it up**: the inventory method and the stock circuits are
  declared in the *Closing Audit* block of the Accounting settings; the
  circuits are also under *Closing Audit > Configuration > Stock
  circuits*. The check runs with the rest of the audit.

* **It is not one figure, it is one per circuit**: A shop has a single
  circuit, merchandise; a company that manufactures has one for raw materials,
  one for supplies and one for packaging, and adding them together produces a
  figure with no accounting meaning at all. Each circuit is declared once per
  company, as the purchase accounts, the variation accounts and the stock
  accounts that belong together, and each one is measured on its own. A
  branch uses the circuits of its parent company, also when whoever audits it
  has no access to the parent, and is measured on its own entries.

* **It only runs where the premise holds**: A company that keeps a periodic
  inventory buys into the expense and never touches the variation, so the
  difference is the whole of its purchases and means nothing. The company says
  once which of the two it keeps, and a periodic one reports the check as not
  applicable instead of raising millions.

* **It comes with its breakdown**: A residue is not corrected, its legs are:
  how much sits in the purchase accounts, how much in the variation, how much
  in the costs linked to the purchase. The finding carries one line per
  account, which is what makes it possible to tell a purchase waiting for its
  invoice from a cost that was never capitalised.

* **Down to the document (ST-10)**: a second check takes each residue down
  to what causes it: the stock entries that hit a purchase account, grouped
  by category and by the account of the category that sent them there; the
  order lines received and not billed and billed and not received at the
  closing date, with their quantities and value; and the entries by hand on
  the purchases or the change in stock. The finding of the residue says how
  much each group explains and how much the other causes do. Each breakdown
  opens as a list that exports to a spreadsheet. It only reads: it proposes
  the reclassification of the stock entries, without reversal, and the
  closing adjustments of the order lines, which reverse on the first day of
  the next month.

* **And it says when the residue is only apparent**: where the variation
  barely moves against the purchases, the circuit is not really being kept,
  and the finding says so rather than letting a figure of millions pass for a
  defect.
""",
    "category": "Inventory/Inventory",
    "depends": [
        # Odoo Community
        "stock_account",
        # Olbrix
        "olb_account_audit_engine",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/stock_audit_circuit_security.xml",
        "data/account_audit_check_data.xml",
        "views/stock_audit_circuit_views.xml",
        "views/res_config_settings_views.xml",
        "views/menuitem.xml",
    ],
    "module_type": "official",
    "application": False,
    "installable": True,
    "auto_install": True,
    "license": "LGPL-3",
}
