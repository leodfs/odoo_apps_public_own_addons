---
title: Kitchen Analysis HR
subtitle: The kitchen analysis by employee: each kitchen order and its stage history keep the employee who sent the order from the till.
edition: Enterprise
---

## Overview

*POS Preparation Display Kitchen Analysis* shows the orders of the preparation display in the backend, with the minutes each order spent in each stage. With the employee login of the point of sale, every order is sent by a known employee: this free module brings that employee to the kitchen analysis, so the manager can compare the service times of each waiter's tables.

It installs by itself when it is among your modules (download it too) and needs no setting.

### What you get

| Feature | What it does |
|---|---|
| Responsible Employee | Each kitchen order keeps the employee of the point of sale order when it reached the preparation display. A later change of cashier on the order does not change it. |
| Kitchen orders by employee | The employee in the list and the form of <span class="menu">Point of Sale › Orders › Kitchen › Kitchen Orders</span>, a search by employee and the grouping **Employee**. |
| Time per stage by employee | The **Stage History** and the **Average Time per Stage** keep the employee of each kitchen order, also after Odoo deletes the order, with the grouping **Employee**. |
| History already written | At installation, the stage history already written gets the employee of its order. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | **Enterprise only** (on premise or Odoo.sh): the preparation display is an Enterprise feature |
| Required apps | *POS Preparation Display Kitchen Analysis* and the employee login of the point of sale (`pos_hr`) |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with *POS Preparation Display Kitchen Analysis*: download it together with it. Once it is among your modules, it **installs by itself** when *POS Preparation Display Kitchen Analysis* and the employee login of the point of sale (`pos_hr`) are both installed. If they already were before it arrived, install it by hand: copy the module folder into your custom addons path, restart the server, and in <span class="menu">Apps</span> click <span class="menu">Update Apps List</span>, search for **POS Preparation Display Kitchen Analysis HR** and click <span class="menu">Activate</span>.

The demo of this manual is the bistro *Harbor Table*: the waiters Marcus Reed and Sarah Kim sign in at the till with their PIN and send the 19 orders of the lunch service to the Kitchen and Bar displays.

## Kitchen orders by employee

In <span class="menu">Point of Sale › Orders › Kitchen › Kitchen Orders</span>, open the search options and choose **Group By › Employee**:

![The kitchen orders grouped by employee: 10 sent by Marcus, 9 by Sarah, with their average completion time](images/en/01_by_employee.png)

The completion time of each group is the average of its orders: 16 minutes for Marcus's tables, 17 for Sarah's.

On the form of a kitchen order, **Responsible Employee** is the employee who sent it:

![The first kitchen order of the service, sent by Marcus](images/en/02_order.png)

## Time per stage by employee

In <span class="menu">Point of Sale › Orders › Kitchen › Average Time per Stage</span> (or in **Stage History**), choose **Group By › Employee**:

![The average minutes in a stage for the orders of each waiter: 4.4 for Marcus, 4.8 for Sarah](images/en/03_time_by_employee.png)

Expand each employee by **Preparation Display** and **Stage** to see in which station their orders waited. As in the kitchen analysis, only the orders that left a stage are averaged.

## Frequently asked questions

**Which employee is it?**
The one logged in at the till when the order was sent, as on the point of sale order. Without employee login, the field stays empty.

**Is it the employee who prepared the order?**
No, the one who sent it. To know who prepared it, the cooks sign in on the display with *POS Preparation Display Employee*.

**What about the orders sent before the module?**
At installation, the stage history already written gets the employee of its order.

**Does it work with Odoo Community?**
No. The preparation display is part of Odoo Enterprise.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
