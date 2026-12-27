{
    'name': 'POS Combo Advanced - Invoice Ticket Format',
    'version': '18.0.1.0.1',
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    'summary': 'Hides the choices included in a combo from the printed invoice '
    'ticket',
    'description': """
POS Combo Advanced - Invoice Ticket Format
==========================================

A combo sold at its own price bills the combo; its choices are included at 0.
On a thermal ticket, a line per included flavour only makes it longer.

* **Hide Combo Components on Invoice**: in *Point of Sale > Configuration >
  Settings > Bills & Receipts*. The invoice ticket of the orders of that point
  of sale shows the combo and its charged choices, and leaves out the choices
  included at 0.

* **Only on paper**: the hidden choices stay on the invoice, its journal
  entries and the stock move.
""",
    'category': 'Sales/Point of Sale',
    'depends': [
        # Addons Olbrix
        'olb_pos_combo_advanced',
        # Addons Olbrix
        'olb_invoice_ticket_format',
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    'data': [
        'views/res_config_settings_views.xml',
        'reports/ir_actions_report_templates.xml',
    ],
    'module_type': 'official',
    'application': False,
    'installable': True,
    'auto_install': False,
    "license": "LGPL-3",
}
