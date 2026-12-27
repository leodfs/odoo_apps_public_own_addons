---
title: Settle Due Reprint
subtitle: Customer account settlements and deposits without lines that come from Odoo 18.0 back in the order list of the point of sale, with their receipt to print again.
edition: Enterprise
---

## Overview

With the `pos_settle_due` module of Odoo Enterprise (settling customer accounts at the till), a customer who bought on account pays their debt at the till, or leaves a deposit.

- **In Odoo 19.0** that payment is recorded with a line, and the order list of the till shows and reprints it natively. For new settlements, this module changes nothing.
- **In Odoo 18.0** the same payment was recorded as an order **without product lines**, with only its payments. After migrating to 19.0, those orders do not show in **Orders** with the filter **Paid** (Odoo dates each order of the list by its last line) and, when selected, the screen shows the "Select an order or scan QR code" placeholder instead of the order, without the button to print the receipt.

This free module is for those orders inherited from 18.0: it lists them again and, once selected, shows the customer, the reference and the amount, with the **Details** and **Print Receipt** buttons of any paid order. In the list it also shows their reference instead of "false", since they have no tracking number.

### What you get

| Feature | What it does |
|---|---|
| In the order list | Paid orders without lines from previous sessions show again in **Orders**, filter **Paid**, and are found by reference or customer. |
| The order, not the placeholder | Selected, a paid order without lines shows its customer, its reference and its amount. |
| Print Receipt and Details | The same buttons as any paid order: print the receipt again or open the order with its payments. |
| Order name | An order without tracking number shows its reference instead of "false". |
| Only paid orders | An order in progress without lines keeps the native placeholder. |

### Who it is for

Companies that used customer account sales of Odoo Enterprise in 18.0, migrated to 19.0 and want to keep finding and reprinting the settlements and deposits of that time.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | **Enterprise only** (on premise or Odoo.sh): it needs the `pos_settle_due` module of Odoo Enterprise |
| Required apps | Point of Sale, with the **Customer Account** payment method |
| Required module | `pos_settle_due` (Odoo Enterprise), installed with it |
| Languages | English, Spanish. Other languages on request. |

### Installation

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Settle Due Reprint</strong> and click <span class="menu">Activate</span>.</li>
</ol>

It has no settings: it works on every point of sale as soon as it is installed. Reload the open points of sale.

## At the till, step by step

<ol class="steps">
<li>In the top bar of the till, open <strong>Orders</strong>.</li>
<li>In the filter, choose <strong>Paid</strong>. Type the reference or the customer in <em>Search Orders...</em> if needed.</li>
<li>Click the order of the settlement: the panel shows the customer, the reference and the amount.</li>
<li>Click <strong>Print Receipt</strong> to print the receipt again, or <strong>Details</strong> to see the order with its payments.</li>
</ol>

![A settlement of Ridgeway Sports made in 18.0, in the list of paid orders](images/en/01_order_list.png)

![The panel of the settlement with Details and Print Receipt](images/en/02_panel.png)

![Details: the order with its two payments, the amount by Card and the same amount, negative, on Customer Account](images/en/03_details.png)

A settlement order of 18.0 has two payments: the amount in the payment method the customer paid with and the same amount, negative, on **Customer Account**. The receipt is Odoo's usual receipt for that order, with its payments, on the printer of the point of sale or in the browser.

## Limitations

- It only serves paid orders without lines, which in practice are the settlements and deposits recorded in 18.0. Settlements made in 19.0 already have a line and Odoo shows them without this module.
- It only changes the order list of the till: the backend already shows these orders in <span class="menu">Point of Sale › Orders</span>.
- The module creates no settlements and does not change how Odoo Enterprise records them.

## Example

At the *Uptown Store* of *Summit Outdoor Co.*, Ridgeway Sports paid their $126.14 debt by card in 18.0: the order *Order 00041-002-0007* has no lines. Now in 19.0 the customer asks for the receipt: Marcus Reed opens **Orders**, filter **Paid**, finds the order, selects it and clicks **Print Receipt**.

## Frequently asked questions

**Do I need it if I started directly on 19.0?**
No. In 19.0 settlements are created with a line and Odoo lists and reprints them natively.

**Does it work with Odoo Community?**
No. Settling debts at the till is a feature of Odoo Enterprise (`pos_settle_due`), which this module needs.

**Is there anything to set up?**
No. Install it and reload the point of sale.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
