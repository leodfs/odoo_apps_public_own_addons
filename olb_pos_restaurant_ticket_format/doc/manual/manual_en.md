---
title: Restaurant Data on the Invoice Ticket
subtitle: The guests, the floor and the table of a restaurant order, printed on its invoice ticket.
edition: Community and Enterprise
---

## Overview

The receipt of the point of sale of a restaurant tells where the order was served and for how many people. The invoice of the same order, printed with the ticket format (*Invoice Ticket Format*), does not: it has the customer, the cashier and the order number, but not the table.

This free module adds that data to the invoice ticket of an order of the point of sale. After the order number it prints:

- **Number of guests**: the guests of the order;
- **Floor**: the floor of its table;
- **Table**: the number of its table.

Each line only appears when the order has that data: a direct sale (without table) only shows its guests. Invoices that do not come from the point of sale are not changed.

### What you get

| Line | When it appears |
|---|---|
| Number of guests | The order has guests. |
| Floor | The order was taken at a table, of a floor. |
| Table | The order was taken at a table. |

No setting, menu, model or access right is added: the data comes from the order of the point of sale.

### Who it is for

Restaurants that give invoices at the register (companies that want the table of a business lunch on the invoice, restaurants where the invoice replaces the receipt) and print them on the 80 mm ticket.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale with the restaurant (`pos_restaurant`), Invoicing |
| Required modules | *POS Ticket Format* (and its own dependencies, among them *Invoice Ticket Format*), of the same publisher |
| Languages | English, Spanish. Other languages on request. |

### Installation

<ol class="steps">
<li>Copy the module folder and its required modules into your custom addons path (or add them to your Odoo.sh repository) and restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span> and click <span class="menu">Update Apps List</span>. Odoo Apps does not download it with <em>POS Ticket Format</em>: download it together with it (it is free). Once it is among your modules, it installs by itself once the restaurant and <em>POS Ticket Format</em> are installed; otherwise search for <strong>POS Restaurant Ticket Format</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Use, step by step

<ol class="steps">
<li>At the till, open the table (table 12 of the <em>Terrace</em> in the demo), set the guests (three) and the customer, add the order and send it to the kitchen as usual.</li>
<li>At the payment, choose the payment method and check <strong>Invoice</strong>, then validate. Odoo creates the invoice of the order.</li>
<li>In the backend, open the invoice (<span class="menu">Point of Sale › Orders › Orders</span>, the order, smart button <strong>Invoice</strong>; or <span class="menu">Invoicing › Customers › Invoices</span>) and print it with the gear menu <span class="menu">⚙ › Print › Ticket Invoices</span>.</li>
</ol>

![The Print menu of the invoice: the invoice ticket](images/en/01_print_menu.png)

The ticket prints, after the order number, the guests, the floor and the table:

![The invoice ticket of table 12: Number of guests 3, Floor Terrace, Table 12](images/en/02_ticket_rows.png)

The same ticket, as the PDF prints it:

![The PDF of the invoice ticket of table 12](images/en/03_ticket_pdf.png)

A direct sale has no table: its ticket only shows the guests.

![The invoice ticket of a direct sale: only Number of guests 2](images/en/04_direct_rows.png)

## Worked example

The demo restaurant *Harbor Table* has the floors *Main Dining* and *Terrace*.

**Case 1, a table.** Emily opens table 12 of the *Terrace* for *Northwind Consulting*, three guests: a Caesar salad, a grilled salmon, a mushroom risotto and a sparkling water. She charges it in cash with **Invoice**. The invoice ticket reads *Number of guests: 3*, *Floor: Terrace*, *Table: 12* after the order number.

**Case 2, a direct sale.** A customer of *Northwind Consulting* buys a classic burger and a lemonade at the counter, two guests, with **Invoice**. The ticket reads *Number of guests: 2*, with no floor and no table.

## Frequently asked questions

**Is there anything to set up?**
No. Once installed, every invoice ticket of a restaurant order shows the data.

**The ticket of an order shows no table.**
The order was not taken at a table (direct sale or takeaway), or it was moved off its table before the payment.

**Does it change the A4 invoice or the receipt of the point of sale?**
No. Only the invoice ticket (*Invoice Ticket Format*) of orders of the point of sale.

**Does it work for invoices created later from the order?**
Yes. The data comes from the order the invoice belongs to, whenever the invoice is printed.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
