---
title: Sale Minimum Price Control - Line Pricelist
subtitle: A sales order line priced with a pricelist of its own takes the minimum price of that pricelist, not the one of the order.
edition: Community and Enterprise
---

## Overview

*Sale Minimum Price Control* checks each sales order line against the minimum price of the margin level of its pricelist. *Sale Order Line Pricelist* lets a line be priced with a pricelist of its own. This free link joins them: the minimum of a line comes from the pricelist the line is really priced with.

### What you get

| Feature | What it does |
|---|---|
| Minimum of the line | From the margin level of the pricelist of the line (or of the sales price level, when that pricelist has no level), not from the pricelist of the order. |
| Updated at once | Choosing or removing the pricelist of a line updates its minimum, its net price warning and the control of the order. |
| Confirmed orders protected | In restrictive mode, changing the pricelist of a line of a confirmed order is controlled like a change of its price, also when it comes from an import or the API. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Sales |
| Own modules it needs | Sale Minimum Price Control and Sale Order Line Pricelist |
| Installed by itself with | Both modules |
| Price | Free |
| Languages | English, Spanish. Other languages on request. |

Odoo Apps does not download it with the modules it links: download it together with them (it is free). Once it is among your modules, Odoo installs it by itself as soon as they are installed.

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository), next to the two modules it links, and restart the Odoo server.</li>
<li>If both modules were already installed before the folder arrived, go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>Sale Minimum Price Control - Line Pricelist</strong> and click <span class="menu">Activate</span> once.</li>
</ol>

There is nothing to set up: the modes and settings are the ones of *Sale Minimum Price Control*.

## How it works

The quotation is on the public price, but the oil filter is priced with the **Dealer** pricelist of its own, with an 8% discount. Its minimum (45.11) is the price of the dealer margin level, so the net price of 41.50 is below it, in red:

![A line with its own pricelist, below the minimum of that pricelist](images/en/01_line_pricelist.png)

Removing the pricelist of the line prices it again with the pricelist of the order: the minimum becomes the one of the sales price level (38.88) and the line is no longer below it:

![The same line back on the pricelist of the order](images/en/02_order_pricelist.png)

| Line | Minimum |
|---|---|
| Pricelist of its own, with a margin level | The minimum of that level. |
| Pricelist of its own, without a margin level | The minimum of the sales price level. |
| No pricelist of its own | As in *Sale Minimum Price Control*: the level of the pricelist of the order. |
| Combo items | Not checked, as in *Sale Minimum Price Control*. |

Approvals work as usual: a pricelist that lowers the net price of an approved line, or raises its minimum, undoes the approval.

## Frequently asked questions

**Do I need to install it?**
No, but you have to download it: Odoo Apps does not bring it with the modules it links. Once it is among your modules, Odoo installs it by itself when both modules are installed.

**Who may choose the pricelist of a line?**
The users with the right of *Sale Order Line Pricelist*. This link does not change it.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
