---
title: Minimum Price off the Self-Order
subtitle: The kiosk and the mobile menu of the point of sale never load the minimum prices of the products, and their orders are never refused.
edition: Community and Enterprise
---

## Introduction

**POS Minimum Price Control** loads the minimum price of each product into the register, to check discounts offline too. The self-order of the point of sale (the **kiosk** and the **mobile menu** with a QR code) loads the products without signing in, on the customer's phone or on a screen in the store.

Without this bridge, that data could include the minimum prices: the lowest margin the company accepts would be visible to customers and visitors. This free bridge, which installs itself with both modules when it is among yours, **keeps the minimum prices out of what the kiosk and the mobile menu load**. The registers of the company still load them as usual.

### What it includes

| Feature | What it does |
|---|---|
| Hidden minimums | The kiosk and the mobile menu load the products and their prices, never the minimum prices. |
| Registers unchanged | The registers of the company still load the minimums to check the lines. |
| Self-order orders | Priced by the server and never refused, neither at the register nor by the server, whoever pays them. |
| Review | A self-order order below the minimum is always marked and gets an activity for the responsible for minimum prices, in both modes. |
| Nothing to set up | Installs itself with POS Minimum Price Control and the self-order of the point of sale when it is among your modules: download it too. No field, menu or setting of its own. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (self-hosted or Odoo.sh) |
| Required apps | Point of Sale, with self-ordering (*pos_self_order*) |
| Required modules | POS Minimum Price Control |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with the two modules: download it together with them. Once it is among your modules, it installs itself as soon as both are installed. If they already were before it arrived, install it by hand:

<ol class="steps">
<li>Copy the module folder into your addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Minimum Price Control - Self-Order</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

It has no settings of its own. Self-ordering is enabled in the point of sale settings (**Self-ordering** section: QR menu or kiosk), and the minimum price check in the **Pricing** section (POS Minimum Price Control).

## How it looks

In the Summit Outdoor demo, the store publishes its QR menu. The customer sees the products and their sales prices, as usual:

![The mobile menu of the store: products and prices, no minimum prices](images/en/01_mobile_menu.png)

The minimum prices (for example 30.00 for the water filter or 92.50 for the rain jacket) never travel to the phone: they are neither on the page nor in the data it loads.

## Self-order orders

The customer cannot change prices or give discounts in the self-order: the server sets the price of each line. So its orders are **never refused** because of the minimum price, neither when the register charges them nor on the server.

If a self-order order ends up below the minimum (for example because a pricelist or a promotion lowers the price), the order is marked **Below Minimum Price** and the responsible for minimum prices of the point of sale gets an activity to review it, whatever the mode.

## Frequently asked questions

**Do the registers stop checking the minimums?**
No. Only the kiosk and the mobile menu stop loading them.

**Who gets the activity?**
The **Responsible for Minimum Prices** of the point of sale or, if empty, the user who opened the session.

**Does it work with Odoo Community?**
Yes. It needs the Point of Sale app with self-ordering.

## Support

For questions or help with the module, write to **{{support}}**. Include your Odoo version and edition and, if you can, a screenshot. Customizations on request.
