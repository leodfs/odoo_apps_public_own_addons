---
title: Purchase Cost History and Kardex
subtitle: From the cost history of a product to its kardex layers and to the changes of its valuation cost made by hand, in one click.
edition: Community and Enterprise
---

## Overview

*Product Purchase Cost History* shows the **acquisition cost** of a product: what it cost to buy, with taxes, bill by bill. The **valuation cost** (the cost Odoo uses to value the stock, for example the running average) has its own history: the kardex layers of *Stock Product Cost Change Log*, and the changes made by hand that Odoo keeps.

This free link puts both histories one click apart, in the **Cost History** tab of the product.

### What you get

| Feature | What it does |
|---|---|
| Valuation History button | Opens the kardex layers of the product (all its variants), newest first, with the quantity, unit cost, value and resulting cost of each movement. |
| Valuation Cost Changes button | Opens the changes of the valuation cost made by hand (a new cost typed on the product, an import), as Odoo keeps them, with the date, the new cost, the description and the user. |
| Same permissions | Each button is shown only to the users who may open what it shows. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Inventory, Purchase, Invoicing |
| Own modules it needs | Product Purchase Cost History and Stock Product Cost Change Log |
| Installed by itself with | Both modules |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself as soon as they are installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to the two modules it links, and restart the Odoo server.</li>
<li>If both modules were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Product Purchase Cost History - Kardex</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

## Usage

Open a product, tab **Cost History**. The two buttons are next to **Full History**:

![The two buttons in the Cost History tab](images/en/01_button.png)

**Valuation History** opens the kardex layers of the product, newest first. The **Resulting Cost** column gives the valuation cost each movement left: in the example, two receipts at 92.50 and 95.00 take the average to 94.08, the deliveries go out at that cost, and the last line is the cost corrected by hand to 94.20.

![The kardex layers of the product](images/en/02_layers.png)

**Valuation Cost Changes** opens the changes of the valuation cost made by hand, newest first. The cost history does not record them a second time: it keeps only what the product cost to buy. The cost a product is given when it is created is not listed: it is not a change.

![The changes of the valuation cost made by hand](images/en/03_cost_changes.png)

## Who sees the buttons

| Button | Shown to |
|---|---|
| Valuation History | Inventory administrators and users with read access to accounting (the users who may read the kardex layers). |
| Valuation Cost Changes | Inventory administrators. |

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when both modules are installed.

**Why are the two costs different?**
The acquisition cost is the price of the last bill with its taxes; the valuation cost is Odoo's stock cost (average, FIFO or standard), without taxes and moved by every receipt and delivery. Each answers a different question: what did it cost to buy, and what is the stock worth.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
