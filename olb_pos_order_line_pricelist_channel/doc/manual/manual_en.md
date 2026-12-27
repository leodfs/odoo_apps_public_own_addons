---
title: Pricelist per Line with Channels at the Point of Sale
subtitle: A pricelist that sells only its products is offered on a line only for the products it sells, at the register and on the server.
edition: Community and Enterprise
---

## Overview

With **POS Pricelist Channel**, a pricelist marked **Only Sell Its Products** sells only the products its rules reach: the Rappi pricelist for hydration, the lantern and the socks; the PedidosYa one for clothing. With **POS Order Line Pricelist**, the cashier chooses the pricelist of each line.

Together, without this bridge, the comparison of a line would offer the Rappi pricelist for a sleeping bag Rappi does not sell. This free bridge, which installs itself with both modules when it is among yours, applies the rules of the channel to the pricelist of each line.

### What you get

| Feature | What it does |
|---|---|
| Only what the pricelist sells | In a point of sale with **Sell only what the pricelist allows**, a pricelist with **Only Sell Its Products** is offered for a line only when one of its rules in force reaches the product (by variant, product, category with its subcategories, or a global rule), whatever its minimum quantity. |
| The same rules as the product screen | The register uses the rules POS Pricelist Channel applies to show the products, also offline. |
| Checked on the server | A line that arrives with such a pricelist for a product it does not sell (data changed while offline, a crafted call) keeps its price, which is already charged, loses the pricelist, and the order says so in its history. |
| Refunds | A refund keeps the pricelist of the line it gives back, even if the rule is gone since. |
| Nothing to install by hand | Installs itself with POS Order Line Pricelist and POS Pricelist Channel when it is among your modules: download it too. No field, menu or setting of its own. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale |
| Required modules | POS Order Line Pricelist, POS Pricelist Channel |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with the two modules: download it together with them. Once it is among your modules, it installs itself as soon as both are installed. If they already were before it arrived, install it by hand:

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Order Line Pricelist Channel</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

Nothing of its own. It follows the settings of both modules:

| Setting | Where | What it decides |
|---|---|---|
| Pricelist per Line | Point of Sale settings, Pricing (POS Order Line Pricelist) | The cashier chooses the pricelist of a line. |
| Sell only what the pricelist allows | Same section (POS Pricelist Channel) | Turns the restriction of the channels on for the point of sale. Without it, every available pricelist is offered for every line. |
| Only Sell Its Products | The pricelist form (POS Pricelist Channel) | The pricelist sells only the products its rules reach. |

The register loads the pricelists and their rules when it starts: reload it after a change.

## At the till

### A product the pricelist does not sell

In the Summit Outdoor demo, the **Rappi** pricelist sells the Hydration category, the lantern and the socks, and **PedidosYa** sells clothing. For the sleeping bag, the comparison offers **Public Price**, **Wholesale**, **Trail Club** and **Dealer**, neither Rappi nor PedidosYa:

![The sleeping bag: neither Rappi nor PedidosYa is offered](images/en/01_not_offered.png)

### A product it sells

The hiking socks are in both pricelists. For 12 pairs, the same comparison also offers **Rappi** (16.09 a pair) and **PedidosYa** (15.79), each with its price:

![The socks: Rappi and PedidosYa are offered](images/en/02_offered.png)

With **Ask the Pricelist When Adding a Product**, a product for which only the pricelist of the order is left is added without asking.

### The pricelist of the order still decides

The pricelist of the order keeps deciding which products the order may have and how it is paid (POS Pricelist Channel). The pricelist of a line only prices that line: its allowed payment methods do not restrict the order.

## On the server

When the order arrives, the server checks every line with a pricelist of its own with the rules in force on the date of the order. A line whose pricelist does not sell its product keeps the price charged, loses the pricelist (the line then follows the pricelist of the order in the reports), and the order notes it in its history.

In the demo, a pair of socks was charged offline with the **Rappi** pricelist just when the administrator took the socks out of that pricelist. When it arrives, the line keeps its price of 16.09 but follows the pricelist of the order (*Public Price*), and the history explains why:

![The order notes the pricelist removed](images/en/03_server.png)

Points of sale without **Sell only what the pricelist allows**, and orders of self ordering (kiosk, QR menu), are not restricted, as in POS Pricelist Channel.

## Frequently asked questions

**A pricelist is missing in the comparison of a line.**
It has **Only Sell Its Products** and no rule in force reaches that product. Add a rule for the product, its category or a global rule, and reload the register.

**Does the minimum quantity of a rule matter?**
No. A rule reaches a product whatever its minimum quantity, as in POS Pricelist Channel; the price then follows the quantity.

**Does it work offline?**
Yes, with the pricelists already loaded in the register. The server checks again when the order arrives.

**Does it work with Odoo Community?**
Yes. It needs the Point of Sale app.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
