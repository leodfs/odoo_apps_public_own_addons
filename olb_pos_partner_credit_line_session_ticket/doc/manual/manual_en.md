---
title: Credit Collections on the Session Ticket
subtitle: Every invoice collected at the till, with the customer, the payment method and the amount, printed on the session ticket.
edition: Enterprise
---

## Introduction

> **Requires Odoo Enterprise.** It depends on *POS Partner Credit Line - Settle Due*, which completes *Point of Sale Settle Due* (`pos_settle_due`), a module that only exists in Odoo Enterprise.

*POS Partner Credit Line - Settle Due* lists the invoices collected at the till on the closing window and on the sales report. *POS Session Report Ticket* prints a 76 mm ticket of the session. This module joins both: the ticket gets a **CREDIT COLLECTIONS** section with every invoice collected.

It is free and installs itself when both modules are installed, as long as it is among your modules: download it too. There is nothing to set up.

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Enterprise (self-hosted or Odoo.sh) |
| Required apps | Point of Sale, Invoicing (or Accounting) |
| Required modules | POS Partner Credit Line - Settle Due, POS Session Report Ticket |
| Languages | English, Spanish |

Copy the module folder into your addons path (or add it to your Odoo.sh repository) and restart the server: Odoo Apps does not download it with the two modules, so download it together with them; once it is among your modules, it installs itself with them. If they were already installed before it arrived, activate it by hand: in <span class="menu">Apps</span> click <span class="menu">Update Apps List</span>, search for <strong>POS Partner Credit Line - Session Report Ticket</strong> and click <span class="menu">Activate</span>.

## The ticket

**Session Report Ticket** in the menu of the till, **Close Register and Print Report**, or the **Session Report Ticket** button of the session in the back office: after the cash count, the section lists, for each invoice collected, the document and the customer, the payment methods and the amount, and the total.

![The CREDIT COLLECTIONS section of the session ticket](images/en/01_session_ticket.png)

| Line | What it shows |
|---|---|
| Document · customer | The invoice collected and its customer, in capitals like the rest of the ticket. |
| Payment method and amount | One line per payment method, with what was collected with it for that document (a credit note applied shows as *Credit notes*). |
| TOTAL | The sum of the collections of the session. |

An invoice paid in two orders of the same session appears twice, once per order. Cancelled orders are left out. Without collections the section is not printed.

## Frequently asked questions

**Do I have to install it?**
No: Odoo installs it when *POS Partner Credit Line - Settle Due* and *POS Session Report Ticket* are both installed.

**Is the total the same as on the closing window?**
Yes: both read the same orders of the session.
