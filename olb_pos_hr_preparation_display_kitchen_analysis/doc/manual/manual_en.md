---
title: Kitchen Analysis HR
subtitle: The kitchen analysis by employee: the kitchen orders show the employee who sent the order from the till, with a grouping by employee.
edition: Enterprise
---

## Overview

*POS Preparation Display Kitchen Analysis* shows the orders of the preparation display in the backend. With the employee login of the preparation display, Odoo already records on each kitchen order the employee who sent it from the till, but the backend does not show it. This free module adds that employee to the kitchen orders of the kitchen analysis, with a search and a grouping by employee.

### What you get

| Feature | What it does |
|---|---|
| Responsible employee | The employee recorded by Odoo on each kitchen order, in the list and the form of <span class="menu">Point of Sale › Orders › Kitchen › Kitchen Orders</span>. |
| Search and grouping | Search the kitchen orders by employee and group them with **Employee**. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 18.0 |
| Edition | **Enterprise only** (on premise or Odoo.sh): the preparation display is an Enterprise feature |
| Required apps | *POS Preparation Display Kitchen Analysis* and the employee login of the preparation display (`pos_hr_preparation_display`, of Odoo Enterprise, installed with the employee login of the point of sale) |
| Languages | English, Spanish. Other languages on request. |

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository) and restart the server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Preparation Display Kitchen Analysis HR</strong> and click <span class="menu">Activate</span>.</li>
</ol>

There is nothing to set up. The demo of this manual is the bistro *Harbor Table*: the waiters Marcus Reed and Sarah Kim sign in at the till with their PIN and send the 19 orders of the lunch service to the Kitchen and Bar displays.

## Kitchen orders by employee

In <span class="menu">Point of Sale › Orders › Kitchen › Kitchen Orders</span>, open the search options and choose **Group By › Employee**:

![The kitchen orders grouped by employee: 10 sent by Marcus, 9 by Sarah](images/en/01_by_employee.png)

On the form of a kitchen order, **Responsible employee** is the employee who sent it:

![The first kitchen order of the service, sent by Marcus](images/en/02_order.png)

## Frequently asked questions

**Which employee is it?**
The one logged in at the till when the order was sent, as Odoo records it on the kitchen order. Without employee login, the field stays empty.

**Is it the employee who prepared the order?**
No, the one who sent it.

**Does it show the minutes per stage by employee?**
Not in Odoo 18. The Odoo 19 version of the kitchen analysis keeps the minutes of each stage, and its HR module groups them by employee.

**Does it work with Odoo Community?**
No. The preparation display is part of Odoo Enterprise.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
