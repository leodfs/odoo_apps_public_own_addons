---
title: Pricelist per Line of Quotations at the Point of Sale
subtitle: A quotation settled at the register keeps the pricelist of each line, and the sales analysis also groups the register by line pricelist.
edition: Community and Enterprise
---

## Introduction

With **Sale Order Line Pricelist**, each line of a quotation can have its own pricelist. With **POS Order Line Pricelist**, the same at the register. Many stores prepare the quotation in Sales and settle it at the counter (*Quotation/Order › Settle the order*).

Without this bridge, the point of sale order that settles the quotation would lose the pricelist of each line, and the sales analysis would group only quotations by line pricelist, not the register. This free bridge, which installs itself with both modules and the link between Sales and the point of sale when it is among your modules:

* makes **each line settled at the register keep the pricelist** it was priced with in the quotation;
* adds the register to the **Line Pricelist** analysis of <span class="menu">Sales › Reporting</span>, next to quotations and sales orders.

### What it includes

| Feature | What it does |
|---|---|
| The quotation keeps its pricelists | When a quotation is settled at the register, each line of the point of sale order takes the pricelist of its sales line. |
| One analysis | **Line Pricelist** in the sales analysis also gives the pricelist of each line sold at the register (its own or that of its order). |
| Nothing to set up | Installs itself with Sale Order Line Pricelist, POS Order Line Pricelist and Point of Sale - Sales when it is among your modules: download it too. No field, menu or setting of its own. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (self-hosted or Odoo.sh) |
| Required apps | Point of Sale, Sales |
| Required modules | Sale Order Line Pricelist, POS Order Line Pricelist, Point of Sale - Sales (*pos_sale*) |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with the required modules: download it together with them. Once it is among your modules, it installs itself as soon as they are installed. If they already were before it arrived, install it by hand:

<ol class="steps">
<li>Copy the module folder into your addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Sale Order Line Pricelist</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

It has no settings of its own. The pricelist per line is enabled in Sales (Sale Order Line Pricelist) and on the point of sale (**Pricelist per Line**, POS Order Line Pricelist).

## Step-by-step use

### 1. The quotation with pricelists per line

In the Summit Outdoor demo, Alpine Gear Distributors orders a sleeping bag at the *Dealer* price, 12 pairs of socks at the *Wholesale* price and a hoodie with the *Trail Club* discount. The quotation has the *Public Price* pricelist, and each line its own pricelist:

![The sales order: each line with its pricelist](images/en/01_sale_order.png)

### 2. Settle at the register

<ol class="steps">
<li>At the register, open <span class="menu">⋮ › Quotation/Order</span>.</li>
<li>Choose the order of Alpine Gear Distributors.</li>
<li>Tap <span class="menu">Settle the order</span>, charge and validate.</li>
</ol>

The point of sale order keeps the pricelist of each line: *Dealer* for the bag (104.00), *Wholesale* for the socks (146.88) and *Trail Club* for the hoodie (60.54), 311.42 in total:

![The point of sale order: the pricelists of the quotation on each line](images/en/02_pos_order.png)

### 3. The sales analysis

In <span class="menu">Sales › Reporting › Sales</span>, in the pivot view, group the rows by **Line Pricelist** and the columns by **Sales Team**. The sales of the register (*Point of Sale* team) show next to those of Sales, split by the pricelist really applied to each line:

![The sales analysis by line pricelist: Sales and the point of sale](images/en/03_sales_analysis.png)

A register line without its own pricelist shows with the pricelist of its order.

## Frequently asked questions

**What if I change the pricelist of a line at the register before charging?**
The line takes the pricelist chosen at the register; the bridge only fills in the lines that arrive without one.

**Does it work with down payments?**
The bridge acts on the lines of the quotation settled at the register; a down payment is a point of sale line of its own.

**Does it work with Odoo Community?**
Yes. It needs the Point of Sale and Sales apps.

## Support

For questions or help with the module, write to **{{support}}**. Include your Odoo version and edition and, if you can, a screenshot. Customizations on request.
