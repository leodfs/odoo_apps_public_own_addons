---
title: Sale Minimum Price Control - Website
subtitle: The online shop sells at the prices the company set for it; the website orders confirmed below the minimum are reviewed afterwards.
edition: Community and Enterprise
---

## Overview

In restrictive mode, *Sale Minimum Price Control* stops any quotation below the minimum price until a user allowed approves its prices. An online shop cannot wait for that: the customer pays at once, at the prices of the shop, which the company itself set in its pricelists (a promotion, a shop price below the list price).

This free link, installed by itself with *Sale Minimum Price Control* and *eCommerce* when it is among your modules, lets the shop sell at its prices and has the orders below the minimum reviewed afterwards. Any change made in the backend by a seller brings the control back.

### What you get

| Feature | What it does |
|---|---|
| Checkout never blocked | The carts the customers open in the shop are marked *Website Checkout*. They are paid and confirmed at the prices of the shop, even below the minimum. |
| Reviewed afterwards | A website order confirmed with a line below the minimum gets an activity *Review the prices below the minimum* for its salesperson, with the lines and their minimums. |
| Changes in the backend controlled | A cart changed by a seller who is not allowed to sell below the minimum, or with lines brought from another order, loses the mark: it is controlled like any quotation and cannot be paid online until it is approved. |
| Only the shop marks a cart | The mark is written by the shop when it creates the cart, never by a user or an import: putting a website on a backend order does not exempt it. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Sales, eCommerce |
| Own modules it needs | Sale Minimum Price Control |
| Installed by itself with | Sale Minimum Price Control and eCommerce |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself as soon as they are installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to Sale Minimum Price Control, and restart the Odoo server.</li>
<li>If Sale Minimum Price Control and eCommerce were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Sale Minimum Price Control - Website</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

There is nothing to set up: the mode (informative or restrictive) and the group *Sell below Minimum Price* are the ones of *Sale Minimum Price Control*. The review activity goes to the salesperson of the order; without one, to the salesperson of the website (<span class="menu">Website › Configuration › Settings</span>), or else to the leader of its sales team.

## The customer buys in the shop

The shop sells the cordless drill 20 % off in December, through its *Online Shop* pricelist: 711.88 before taxes, below its minimum of 821.40. The customer adds it to the cart:

![The cart, at the price of the shop](images/en/01_cart.png)

and goes through the checkout as usual, up to the payment:

![The payment step](images/en/02_payment.png)

The payment is accepted and the order confirmed, as in a standard shop:

![The order paid and confirmed](images/en/03_paid.png)

## The salesperson reviews the order

In the backend, the confirmed order shows its line below the minimum in red, and its salesperson has an activity **Review the prices below the minimum**, with each line, its price and its minimum. The history of the order keeps them too.

![The review activity of the website order](images/en/04_review.png)

The **Website Checkout** box (tab *Other Info*) shows that the order is a cart of the shop. Nobody can tick it by hand.

![Website Checkout on the order](images/en/05_web_checkout.png)

The review does not undo anything: it is for the team to check the prices of the shop (a promotion too deep, a pricelist to fix) and to act on the order if needed.

## A cart changed in the backend

Some carts are completed by a seller: a discount for a customer, a line added by phone. When a user who is not allowed to sell below the minimum changes the lines of a cart (a price, a discount, a global discount, a reward, a line added or taken out), or lines of another order are brought into it, the cart leaves the prices of the shop. In the example, the seller gave a 5 % global discount to a cart that already had the drill at the shop price:

![The cart changed by the seller, below the minimum](images/en/06_changed.png)

The history of the order says so:

![The message in the history](images/en/07_message.png)

From then on the cart is controlled like any quotation. Its customer can still go through the checkout, but the payment is refused until a user allowed approves the prices:

![The payment refused until the prices are approved](images/en/08_waiting.png)

Once the prices are approved (button **Approve Prices**), the customer pays and the order is confirmed.

| Change | Mark *Website Checkout* |
|---|---|
| The shop itself (quantities, its prices, its rewards, an abandoned cart of the shop merged into another one) | Kept. |
| A user allowed to sell below the minimum | Kept: that user may sell below the minimum. |
| Any other user of the company changing the lines | Removed; a message in the history. |
| Lines brought from an order that is not a cart of the shop | Removed. |
| The shop pricing the cart again afterwards | Not restored: an approval is the way back. |

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when Sale Minimum Price Control and eCommerce are both installed.

**What if I want the shop never to sell below the minimum?**
Keep the prices of the shop pricelists at or above the minimum. The review activities tell you when a promotion goes below it.

**Does it work in informative mode?**
Yes. In informative mode no order is blocked anyway; a website order confirmed below the minimum still gets its review activity.

**Can a seller mark an order as a cart of the shop?**
No. Only the shop marks the carts it creates.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
