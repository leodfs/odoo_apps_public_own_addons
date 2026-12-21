---
title: POS Session Delivery
subtitle: Which delivery of the session took the goods of each order, when the point of sale groups its deliveries at closing.
edition: Community and Enterprise
---

## Overview

When the stock of the point of sale is updated at the closing of the session (the default of Odoo), the goods sold during the session do not leave one order at a time. At closing, Odoo groups them in one delivery per destination, and those deliveries are not linked to the orders whose goods they carry: the delivery only knows its session.

That is enough for the stock, but not for a module that follows an order to its delivery and back: which delivery took the goods of this order? Which orders does this delivery carry? **POS Session Delivery** answers both, with the same rule Point of Sale uses to group the goods. It has no menu nor setting: it is installed with the modules that use it.

### What you get

| Feature | What it does |
|---|---|
| As Point of Sale decides it | The same rule as the closing of the session: the orders to ship later and those with a delivery of their own are not in the deliveries of the session; one delivery per destination. |
| The destination | The customer location of the customer of the order, else the destination of the operation type of the point of sale. |
| Both ways | From an order, the delivery of its session; from a delivery of the session, its orders. |
| Returns apart | A return of the session (goods coming back) carries no order. |

### Who it is for

It is a technical base. You get it with modules such as POS Stock Restrict, whose smart button **Sold Without Stock** appears on the delivery of the session too.

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale |
| License | LGPL-3, free |
| Languages | English, Spanish. Other languages on request. |

It is installed with the modules that depend on it. To install it by hand:

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Session Delivery</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## The deliveries of a session

In the example, the Mall Kiosk sold three orders in one session: two to walk-in customers and one to the Northwind Hotel, whose contact has its own customer location, *Hotels*. At closing, Odoo made two deliveries, one per destination. Open the session in <span class="menu">Point of Sale › Orders › Sessions</span> and click the smart button **Pickings**:

![The two deliveries of the session, one per destination](images/en/01_deliveries.png)

Each delivery has the session as its **Source Document** and no order of its own:

![A delivery of the session: its source document is the session](images/en/02_delivery.png)

With this module, the delivery to *Hotels* knows it carries the order of the Northwind Hotel, and the delivery to *Customers* the two other orders. The modules that depend on it use that link; for instance, POS Stock Restrict shows on the delivery of the session what the register sold without stock in those orders.

| Order | Goes in a delivery of the session? | Which one |
|---|---|---|
| A normal order | Yes | The one going to the customer location of its customer, else to the destination of the operation type. |
| An order to ship later | No | It gets a delivery of its own when it is shipped. |
| An order with a delivery of its own (stock updated in real time) | No | Its own. |
| A return of the session | — | It carries no order. |

## For developers

| Method | Returns |
|---|---|
| `pos.order._get_pos_session_deliveries()` | The deliveries of their sessions that took the goods of these orders. |
| `stock.picking._get_pos_session_delivery_orders()` | The orders whose goods this delivery of a session took. |
| `pos.order._pos_session_delivery_destination()` | Where the delivery of the session takes the goods of this order. |
| `pos.order._goes_in_pos_session_delivery()` | Whether the goods of this order leave in a delivery of its session. |

## Frequently asked questions

**My point of sale updates the stock in real time.**
Then each order has its own delivery and this module finds no delivery of the session for it; nothing changes for you.

**Does it change how Odoo groups the deliveries?**
No. It only reads what Odoo did.

**Does it work with Odoo Community?**
Yes. Point of Sale is in Community.

## Support

For questions or help with the module, write to **{{support}}**. Include your Odoo version and edition and, if you can, a screenshot. Customizations on request.
