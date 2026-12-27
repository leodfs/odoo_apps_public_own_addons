---
title: POS Order Line Pricelist Employee Access
subtitle: Choosing the pricelist of a line changes its price: only the employees with the Change Price access do it, at the register and on the server.
edition: Community and Enterprise
---

## Overview

With **POS Employee Access**, each employee has, among others, the **Change Price** access: without it, the **Price** key of the numpad is disabled. With **POS Order Line Pricelist**, the cashier changes the price of a line by choosing its pricelist.

Without this bridge, an employee who may not change prices could still lower one by choosing a cheaper pricelist for the line. This free bridge, which installs itself with both modules when it is among yours, makes the pricelist of a line follow the same access.

### What you get

| Feature | What it does |
|---|---|
| One access for prices | A cashier without the **Change Price** access has no **Line Pricelist** button (next to **Note** or in the actions), and adding a product does not ask for the pricelist. |
| The cashier of the moment | The access of the employee logged in counts; without employee login, the one of the employee of the user. A user without employee is not restricted, as in POS Employee Access. |
| On top of the other rules | The access only narrows who chooses: with **Only Managers Change the Pricelist of a Line** or **Price Control**, the cashier must also be one of those who may (managers, advanced employees, holders of **Change the Pricelist of POS Lines**). |
| Checked on the server | A line chosen by a cashier without the access (an order made offline before the access changed, a crafted call) keeps its price, loses the pricelist, and the order says so in its history. |
| Refunds | A refund keeps the pricelist of the line it gives back, whoever makes it. |
| Nothing to install by hand | Installs itself with POS Order Line Pricelist and POS Employee Access when it is among your modules: download it too. No field, menu or setting of its own. |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale, Employees |
| Required modules | POS Order Line Pricelist, POS Employee Access |
| Languages | English, Spanish. Other languages on request. |

It is free, but Odoo Apps does not download it with the two modules: download it together with them. Once it is among your modules, it installs itself as soon as both are installed. If they already were before it arrived, install it by hand:

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Order Line Pricelist Employee Access</strong> and click <span class="menu">Activate</span>.</li>
</ol>

## Configuration

In <span class="menu">Employees</span>, open the employee and, in the **Settings** tab, section **Accesses Point of Sale**, uncheck **Change Price** for those who may not change prices:

![Sarah Kim may not change prices](images/en/01_employee.png)

An access changed in the backend reaches the open registers at once (POS Employee Access).

## At the till

Sarah Kim, without the access, adds the daypack: there is no tag button next to **Note**, nor **Line Pricelist** in the actions, and the **Price** key is disabled. The line keeps the pricelist of the order:

![No line pricelist for Sarah Kim](images/en/02_till.png)

Marcus Reed, with the access, sees the button and chooses the pricelist of a line as usual.

## On the server

When the order arrives, the server checks the access of the employee of the order (or, without employee login, of the employee of its user). A line with a pricelist chosen by a cashier without the access keeps the price charged, loses the pricelist, and the order notes: *These lines came with a pricelist chosen by a cashier who may not change the pricelist of a line*.

## Frequently asked questions

**The button is gone for a manager.**
The manager's employee has **Change Price** unchecked: the access narrows the managers too.

**A cashier with the access does not see the button.**
With **Only Managers Change the Pricelist of a Line** or **Price Control**, only managers, advanced employees and holders of **Change the Pricelist of POS Lines** choose. See the manual of POS Order Line Pricelist.

**Does it work with Odoo Community?**
Yes. It needs the Point of Sale and Employees apps.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
