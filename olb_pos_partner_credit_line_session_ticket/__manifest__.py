{
    "name": "POS Partner Credit Line - Session Report Ticket",
    "version": "19.0.1.0.0",
    "author": "Olbrix",
    "company": "Olbrix",
    "maintainer": "Olbrix",
    "support": "l30dfs@gmail.com",
    "summary": "Credit collections of the session on the session report ticket",
    "description": """
POS Partner Credit Line - Session Report Ticket
===============================================

Bridge between *POS Partner Credit Line - Settle Due* and *POS Session Report Ticket*,
installed on its own when both are.

The session report ticket gets a *Credit Collections* section: each invoice
collected at the till, with the customer, the amount and the payment methods,
and the total. The same rows as the closing window and the sales details
report, for one session or a group of them.
""",
    "category": "Sales/Point of Sale",
    "depends": [
        # Olbrix
        "olb_pos_partner_credit_line_settle_due",
        "olb_pos_session_report_ticket",
    ],
    "images": [
        "static/description/banner.png",
        "static/description/icon.png",
    ],
    "data": [
        "reports/ir_actions_report_templates.xml",
    ],
    "auto_install": True,
    "installable": True,
    "application": False,
    "license": "LGPL-3",
    "module_type": "official",
}
