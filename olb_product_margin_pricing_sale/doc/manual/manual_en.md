---
title: Product Margin Pricing - Sales
subtitle: The margin levels and the margins of every product in the menus of Sales, for the people who set the prices.
edition: Community and Enterprise
---

## Overview

*Product Margin Pricing* calculates the sales price and the pricelist prices of each product from its final purchase cost and a margin per level. Its screens open from the buttons of its settings. This free link puts them where the sales team works: in the menus of the Sales app.

### What you get

| Feature | What it does |
|---|---|
| Margin Levels menu | <span class="menu">Sales › Configuration › Margin Levels</span>: the levels, their default and minimum margins and the margins by category. |
| Product Margins menu | <span class="menu">Sales › Products › Product Margins</span>: every margin of every product, editable in the list. |
| Same permissions | The menus follow the rights of *Product Margin Pricing*: nobody gets a right they did not have. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Sales |
| Own modules it needs | Product Margin Pricing (and Product Purchase Cost History, which it needs) |
| Installed by itself with | Sales and Product Margin Pricing |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

This is a link module: it has nothing to set up. Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself the moment the last of Sales and Product Margin Pricing is installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to Product Margin Pricing, and restart the Odoo server.</li>
<li>If Sales and Product Margin Pricing were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Product Margin Pricing - Sales</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

## The menus

**Margin Levels** is in <span class="menu">Sales › Configuration</span>, in the *Products* section:

![Margin Levels in the configuration of Sales](images/en/01_config_menu.png)

It opens the same levels as the **Margin Levels** button of the settings: the sales price level and one level per pricelist, each with its default margin, its optional minimum margin and its margins by category.

**Product Margins** is in <span class="menu">Sales › Products</span>. It lists the margins of every product and level, with the cost they start from, the calculated price and the minimum price:

![Product Margins in the products of Sales](images/en/02_product_margins.png)

How levels, margins, rounding and minimum prices work is explained in the manual of *Product Margin Pricing*.

## Who sees them

| Menu | Shown to | What they can do |
|---|---|---|
| Margin Levels | The group *Manage Margins and Prices* | Create and change levels, margins and rounding. |
| Product Margins | The group *Show Product Cost* (the users who may see the product costs) | Read the margins and prices. Members of *Manage Margins and Prices* (who see the costs too) also change them. |

A salesperson without those rights sees neither menu: the margins and costs stay out of sight.

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when Sales and Product Margin Pricing are both installed.

**Does it change the prices or the sales orders?**
No. It only adds the two menus. The prices come from *Product Margin Pricing*; warning or stopping sales below the minimum price is the job of *Sale Minimum Price Control*.

**I use only the Point of Sale.**
Then this link is not installed (it needs Sales). *POS Minimum Price Control* adds the same menus to the Point of Sale.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
