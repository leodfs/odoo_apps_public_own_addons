---
title: Items Count
subtitle: How many items the customer is paying for, on the order and on the receipt.
edition: Community and Enterprise
---

## Overview

When an order has several products, and several units of some of them, the cashier has to add them up to check the bag, and the customer often asks how many items they are paying for. Odoo shows the lines and the amount of the order, not the number of items.

This module shows the number of items on the order of the point of sale and on the receipt. There is nothing to set up: once installed, the count is on every point of sale of the database.

### What you get

| Feature | What it does |
|---|---|
| Items on the order | *Total Items*, the first row of the order summary, above *Taxes* and *Total*, updated as products are added or removed. |
| Items on the receipt | The same count on the receipt, as *Total Items*, right below the total: on paper, on screen and in the receipt sent by email. |
| Units, not lines | Quantities are added up: three pairs of socks are three items. |
| Combos | A combo counts as one item, whatever products it holds. |
| Products given back | A line with a negative quantity is not counted. |
| Offline | The count is worked out in the till: it needs no connection. |

### Who it is for

Shops that pack the order at the till, and any business that wants the number of items in front of the cashier and on the receipt.

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale |
| Languages | English, Spanish. Other languages on request. |

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Items Count</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

There is nothing to configure: the module adds no setting, field, menu, access group or scheduled action. An open till shows the count once it is reloaded after the installation. To stop showing it, uninstall the module.

## At the till

The order shows **Total Items** as the first row of its summary, above *Taxes* and *Total*. It changes as soon as a product is added, a quantity is changed or a line is removed.

![The order counts 7 items: 2 water bottles, a backpack, 3 pairs of socks and a camping kit](images/en/01_cart.png)

In the example the order has 2 Water Bottle 1L, a Trail Backpack 30L, 3 Hiking Socks and a Camping Kit, a combo with a Camping Lantern and a Sleeping Bag: 2 + 1 + 3 + 1 = 7 items, for $ 338.46. The kit counts once; the two products inside it are not counted again.

### How the items are counted

| Line of the order | What it adds |
|---|---|
| A product with quantity 3 | 3 |
| A combo (the combo line) | Its quantity: 1 for one kit |
| The products inside a combo | Nothing: they belong to the combo |
| A product sold by weight, 0.75 kg | 0.75 |
| A line with a negative quantity (a product given back) | Nothing |

The count is shown with the decimals of the quantities, without trailing zeros: *7* for whole units, *7.75* when a product sold by weight is on the order.

### Products given back

A line with a negative quantity, made with the <span class="menu">+/-</span> key of the numpad or by a refund, is not an item sold and is not counted. In the example 2 Hiking Socks are sold and 1 Water Bottle 1L is given back ($ 10.71 in all): the order counts 2 items. A refund order, where every line is negative, shows 0 items.

![An order with 2 pairs of socks sold and a water bottle given back counts 2 items](images/en/03_return.png)

## On the receipt

The receipt shows the same count, **Total Items**, right below the total, so the customer can check it too. It is on the printed receipt, on the receipt screen, on a receipt printed again from <span class="menu">Orders</span> and on the image of the receipt sent by email.

![The receipt of the order counts the same 7 items, below the total](images/en/02_receipt.png)

## What is saved

The count is not saved: it is worked out from the lines of the order each time the order or the receipt is shown. The order keeps its lines and quantities as usual, so the backend, the reports and the invoices do not change. As the till works it out on its own, the count also shows when the till has no connection.

## Frequently asked questions

**Does it count lines or units?**
Units. A line with 3 units adds 3.

**Is there anything to set up?**
No. The count shows on every point of sale of the database as soon as the module is installed.

**Can it be shown on one point of sale only?**
No. It shows on all of them.

**Why does a refund show 0 items?**
A refund has negative quantities: products given back are not items sold.

**Is the count saved with the order?**
No. It is worked out from the lines on the screen and on the receipt.

**Does it work with Odoo Community?**
Yes. It only needs the Point of Sale app.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
