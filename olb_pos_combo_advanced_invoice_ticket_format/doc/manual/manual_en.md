---
title: POS Combo Advanced - Invoice Ticket Format
subtitle: The invoice ticket of a combo sold at its own price, without a line for every choice it includes.
edition: Community and Enterprise
---

## Overview

With *POS Combo Advanced*, a combo is sold at the price of its product and its choices are included at 0: the invoice bills the combo line with its price, followed by a line at 0 for every included choice. On an A4 invoice that is fine. On the 80 mm ticket of *Invoice Ticket Format*, printed at the counter, each included drink, side or flavour adds a line that the customer does not pay for.

This free module adds one setting per point of sale. When it is on, the invoice ticket of the orders of that point of sale shows the combo and its charged choices, and leaves out the choices included at 0. Only the printed ticket changes: the invoice, its journal entries and the stock moves keep every line.

### What you get

| Feature | What it does |
|---|---|
| Hide Combo Components on Invoice | A setting in the *Bills & Receipts* section of each point of sale. |
| Shorter ticket | The invoice ticket leaves out the choices of a combo invoiced at 0. |
| Charged choices kept | A choice that adds its extra price is billed, so it stays on the ticket. |
| Only on paper | The invoice, the A4 format, the journal entries and the stock are not changed. |

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required modules | *POS Combo Advanced* and *Invoice Ticket Format* |
| Languages | English, Spanish. Other languages on request. |

### Installation

It is free, but Odoo Apps does not download it with *POS Combo Advanced* or *Invoice Ticket Format*: download it together with them. Once it is among your modules, it installs by itself when both are installed. If they already were before it arrived, install it by hand: <span class="menu">Apps</span>, <span class="menu">Update Apps List</span>, search for **POS Combo Advanced - Invoice Ticket Format** and click <span class="menu">Activate</span>.

The setting starts unchecked on every point of sale: the ticket does not change until you check it. A database that already had both modules gets this one with the upgrade of *POS Combo Advanced* to 19.0.1.0.1.

## Configuration

Go to <span class="menu">Point of Sale › Configuration › Settings</span>, choose the point of sale and, in the **Bills & Receipts** section, check **Hide Combo Components on Invoice**:

![Hide Combo Components on Invoice in the Bills & Receipts section](images/en/01_setting.png)

Save. The setting is read when the ticket is printed: it applies to the invoices of that point of sale printed from then on, old ones included.

## The ticket, before and after

Open the invoice of the order and print it with <span class="menu">⚙ › Print › Ticket Invoices</span>. The order of the demo has two Burger Combos, an Italian Lunch and a Pastry Box.

Without the setting, every choice is on the ticket, the included ones at 0:

![The invoice ticket with every choice](images/en/02_ticket_all.png)

With the setting, the ticket shows each combo with its price and only the choices that are billed (the charged ones and the extra pieces):

![The same invoice: the combos and their charged choices](images/en/03_ticket_hidden.png)

The totals, the taxes and every other part of the ticket are the same.

## Good to know

- A line is left out when it is at 0 and its product is a choice of a combo in that order. If the same product is also sold on its own in that order with a 100% discount, that line is at 0 too and is left out as well.
- Only the ticket of *Invoice Ticket Format* changes. The A4 invoice and the PDF sent by e-mail still list every choice.
- An invoice that groups orders of several points of sale hides the choices if one of those points of sale has the setting on.

## Frequently asked questions

**The ticket still shows the included choices.**
Check the setting on the point of sale of the order and print the ticket again.

**Is a choice that costs extra hidden?**
No. Only the lines at 0 are left out; a charged choice is billed and stays.

**Does it change the invoice or the accounting?**
No. The invoice keeps every line, with the same journal entries and stock moves; only the printed ticket is shorter.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can.
