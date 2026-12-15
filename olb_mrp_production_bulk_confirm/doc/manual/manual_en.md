---
title: MRP Production Bulk Confirm
subtitle: Select the draft manufacturing orders of the day and confirm and plan them in one click. An order that cannot be confirmed stays in draft with the reason in its chatter, and the others go on.
edition: Community and Enterprise
---

## Overview

The planner prepares tomorrow's orders in the afternoon: a batch of cheddar, the wedges to cut, the gift boxes to pack. Each one is a draft until someone opens it and clicks *Confirm*, then *Plan*. With ten orders a day that is twenty clicks, and when one order refuses to confirm the planner has to remember which ones are left.

This module confirms and plans a whole selection at once. Each order is handled on its own: if one fails, it stays in draft with the reason written in its chatter, and the rest of the selection is confirmed anyway.

### What you get

| Feature | What it does |
|---|---|
| Confirm and plan button | A check button above the list of manufacturing orders, visible when orders are selected. |
| Server action | *Actions › Mass validation of manufacturing orders* does the same from the list or the form. |
| Drafts only | Every selected draft order is confirmed and its work orders are planned; orders in any other state are left as they are. |
| One order does not stop the others | An order that cannot be confirmed stays in draft, nothing it started to write is kept, and its chatter says why. |
| Result at a glance | A notification says how many orders were confirmed, how many failed and which ones, and how many were not drafts. |
| Trace | Each confirmed order says *Order confirmed and planned in bulk.* in its chatter. |

### Who it is for

* **Production planners** who release the orders of the next day in one go.
* **Supervisors** who confirm orders that someone else prepared.

## Requirements and installation

| | |
|---|---|
| Odoo version | 18.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Odoo apps | Manufacturing |
| Own modules it needs | None |
| Languages | English, Spanish. Other languages on request. |

<ol class="steps">
<li>Copy the module folder and the folders of the modules it needs into your custom addons path (or add them to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>MRP Production Bulk Confirm</strong> and click <span class="menu">Activate</span>. Odoo installs the apps and modules it needs with it.</li>
</ol>

The module has no setting. The button and the action are shown to the users of Manufacturing (*Manufacturing / User* and above).

## Daily use

<ol class="steps">
<li>Go to <span class="menu">Manufacturing › Operations › Manufacturing Orders</span> and filter the drafts you want to release (for example, by scheduled date).</li>
<li>Tick the orders. The check button <strong>Confirm and plan</strong> appears above the list.</li>
<li>Click it. Odoo confirms each draft and plans its work orders, then shows the result.</li>
</ol>

![Four draft orders for 16 December selected: the Confirm and plan button above the list](images/en/01_selection.png)

The same action is in the *Actions* menu, as **Mass validation of manufacturing orders**:

![Actions › Mass validation of manufacturing orders](images/en/02_action_menu.png)

## Worked example: the orders of 16 December

The demo company, **Valley Creek Creamery**, prepares four drafts for 16 December:

| Source | Product | Quantity | Note |
|---|---|---|---|
| MFG-BULK-1 | Cheddar Block | 200 kg | Yield 0.95 |
| MFG-BULK-2 | Cheddar Wedge 250 g | 120 Units | |
| MFG-BULK-3 | Holiday Gift Box | 15 Units | |
| MFG-BULK-4 | Farmhouse Gouda Wheel | 30 Units | Unit Mass not set yet |

The Gouda is made in *Presentation* mode (*MRP Consumption Factor*), which needs the real mass of the wheel before the order is confirmed. Nobody has weighed the curd yet, so that order cannot be confirmed.

The planner selects the four orders and clicks **Confirm and plan**. The notification says that three orders were confirmed and one failed, and names it:

![Three orders confirmed, MFG-BULK-4 refused](images/en/03_notification.png)

The Gouda order is still a draft. Its chatter keeps the reason, so whoever opens it knows what to fix:

![The refused order: the reason in its chatter](images/en/04_failed_chatter.png)

The confirmed orders have their work orders planned and a note in the chatter:

![A confirmed order: Order confirmed and planned in bulk.](images/en/05_confirmed_chatter.png)

Once the wheels are weighed, the planner types the Unit Mass on MFG-BULK-4 and confirms it, alone or with the next selection.

## How it works

For each selected order, in the order of the selection:

1. An order that is not a draft is counted as *not a draft* and left alone.
2. A draft is confirmed and its work orders are planned, inside a savepoint of its own.
3. If anything fails (a missing field, a rule of another module, a planning error), everything that order wrote is rolled back, the order stays in draft and the error message is posted in its chatter.
4. The next order is processed.

At the end the notification gives the three counts and the references of the orders that failed.

## Limits

* The orders are confirmed with the rights of the user who clicks. A user who cannot confirm an order by hand cannot confirm it in bulk either.
* Planning follows Odoo's own rules: work centers, working hours and the order of the selection.
* A very large selection is processed in one request. For hundreds of orders, release them in batches.

## Frequently asked questions

**Does it confirm orders that are already confirmed?**
No. Only drafts. The others are counted in the notification and left as they are.

**What happens to an order that fails?**
It stays in draft, nothing it started to write is kept, and its chatter says why. Fix the cause and confirm it again.

**Can I use it from the form of one order?**
Yes, from *Actions › Mass validation of manufacturing orders*; it is the same as clicking *Confirm* and *Plan*.

## The Manufacturing family

This module is one piece of a family for plants that run on Odoo Manufacturing, each piece on its own or all together. *Manufacturing Suite* (free) installs them at once.

| Module | What it does |
|---|---|
| MRP Production Costs | Planned and real cost of every manufacturing order: materials, labor with the employee cost, indirect costs and the extra cost of subcontracting, with PDF reports. |
| MRP Production Byproduct Costs | The byproducts in the cost of the order and the unit cost net of their value. |
| MRP Consumption Factor | Components consumed by the real yield of the order or by the real mass of a variable-weight product. |
| MRP Kit Component COGS | The cost of sales of kits that are not stored, one line per component, on customer invoices. |
| MRP Unbuild from Picking | Unbuild the manufactured products of an internal transfer from the transfer itself. |
| MRP Auto Generate Lot | The lot of the finished product written on confirmation, by date or by Julian day and shift. |
| MRP Production Bulk Confirm | Confirm and plan a selection of orders in one click; one failure does not stop the rest. |
| MRP Moves History Fields | Free link: consumption, finished product, byproduct and unbuild told apart in the moves history. |

The manufacturing checks of the closing audit (*MRP Audit Checks*: orders that stopped moving, finished goods without a value, components at zero cost) belong to the audit family and are sold apart.

## Support

Questions, installation, customizations and translations: write to **{{support}}**, {{author}}. Tell us your Odoo version and, for a problem, send a screenshot.
