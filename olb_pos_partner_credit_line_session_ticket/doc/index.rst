=================================================
POS Partner Credit Line - Session Report Ticket
=================================================

Prints the credit collections of the session (*POS Partner Credit Line - Settle Due*)
on the session ticket (*POS Session Report Ticket*).

Requirements
============

* Odoo 19.0 Enterprise (on premise or Odoo.sh)
* *POS Partner Credit Line - Settle Due* (``olb_pos_partner_credit_line_settle_due``)
* *POS Session Report Ticket* (``olb_pos_session_report_ticket``)

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

Installed automatically when both modules are installed.

Usage
=====

* The session ticket gets a **CREDIT COLLECTIONS** section after the cash
  count: each invoice collected with its customer, payment methods and
  amount, and the total. Without collections it is not printed.

Support
=======

l30dfs@gmail.com
