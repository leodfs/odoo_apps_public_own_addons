---
title: Minimum Price with a Pricelist per Line
subtitle: At the register, the minimum price of a line with its own pricelist comes from the margin level of that pricelist, not from the one of the order.
edition: Community and Enterprise
---

## Introduction

With **POS Minimum Price Control**, the register compares each line with the minimum price of the margins: the one of the margin level of the pricelist of the order. With **POS Order Line Pricelist**, the cashier can give a line its own pricelist, for example *Dealer* for a backpack inside an order at *Public Price*.

Without this bridge, that line would be compared with the minimum of the pricelist of the order: a minimum that does not match the price it is sold at. This free bridge, which installs itself with both modules when it is among yours, makes **the line take the minimum of the margin level of its own pricelist** (or of the sales price level when the pricelist has no level), at the register and on the server, the same way.

### What it includes

| Feature | What it does |
|---|---|
| The minimum of the line's pricelist | A line with its own pricelist (and the items of a combo priced that way) is compared with the minimum of the margin level of that pricelist. |
| No level on the pricelist | If the line's pricelist has no margin level, the sales price level applies, as for any pricelist. |
| At the register | The line in red, the warning and the dialog when paying use that minimum, offline too. |
| On the server | The server checks with the same minimum when the order arrives. |
| Nothing to set up | Installs itself with POS Minimum Price Control and POS Order Line Pricelist when it is among your modules: download it too. No field, menu or setting of its own. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (self-hosted or Odoo.sh) |
| Required apps | Point of Sale |
| Required modules | POS Minimum Price Control, POS Order Line Pricelist |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with the two modules: download it together with them. Once it is among your modules, it installs itself as soon as both are installed. If they already were before it arrived, install it by hand:

<ol class="steps">
<li>Copy the module folder into your addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Minimum Price Control - Line Pricelist</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

It has no settings of its own. It follows those of both modules:

| Setting | Where | What it decides |
|---|---|---|
| Margin Levels | <span class="menu">Settings › Margin Pricing › Margin Levels</span> | The minimum margin of each pricelist and of the sales price. |
| Prices below the Minimum | Point of sale settings, Pricing (POS Minimum Price Control) | The mode of the check: as the company, disabled, informative or restrictive. |
| Pricelist per Line | The same section (POS Order Line Pricelist) | The cashier chooses the pricelist of a line. |

In the Summit Outdoor demo, the **Shop price** level (sales price) has a minimum margin of 25 % and the **Dealer** level (Dealer pricelist) one of 15 %.

## At the register

The Trail Backpack 30L costs 55.00. At *Public Price* (88.00) its minimum is the shop price one: 68.75. At the *Dealer* price (71.50), its minimum is the Dealer level one: 63.25.

In the demo, the cashier gives the backpack the **Dealer** pricelist and then 15 % off: 60.78. The line is compared with the 63.25 minimum of its pricelist, turns red and the cashier gets the warning:

![The backpack with the Dealer pricelist and 15 % off: below the minimum of 63.25](images/en/01_line_minimum.png)

When paying, the dialog of the lines below the minimum shows that same minimum, and in restrictive mode the payment is not validated until the line is fixed (unless the cashier is allowed).

A line that follows the pricelist of the order is compared, as always, with the minimum of the pricelist of the order.

## On the server

When the order arrives, the server computes the minimum of each line with its own pricelist, like the register. An order charged offline below that minimum is kept and marked, as in POS Minimum Price Control.

## Frequently asked questions

**What if the line's pricelist has no margin level?**
The line takes the minimum of the sales price level, like any pricelist without a level.

**And combos?**
The items of a combo priced with its own pricelist take the minimum of that pricelist.

**Does it work offline?**
Yes, with the minimums already loaded in the register. The server checks again when the order arrives.

**Does it work with Odoo Community?**
Yes. It needs the Point of Sale app.

## Support

For questions or help with the module, write to **{{support}}**. Include your Odoo version and edition and, if you can, a screenshot. Customizations on request.
