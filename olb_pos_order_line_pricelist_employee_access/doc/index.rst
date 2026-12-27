========================================
POS Order Line Pricelist Employee Access
========================================

Bridge between *POS Order Line Pricelist* and *POS Employee Access*: choosing
the pricelist of a line changes its price, so only the employees with
the **Change Price** access do it, at the register and on the server.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Point of Sale and Employees apps; *POS Order Line Pricelist* and
  *POS Employee Access*

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

It installs itself when both modules are installed. To install it by hand,
copy the ``olb_pos_order_line_pricelist_employee_access`` folder into your custom
addons path (or your Odoo.sh repository), restart the server, then in
**Apps** click **Update Apps List**, search for *POS Order Line Pricelist
Employee Access* and click **Activate**.

Configuration
=============

None of its own: uncheck **Change Price** on the employees who may not
change prices (employee form, tab *Settings*, section *Accesses Point of
Sale*).

Usage
=====

* Without the access, the **Line Pricelist** button is gone and adding a
  product does not ask for the pricelist.
* A line chosen by a cashier without the access keeps its price, loses the
  pricelist, and the order notes it in its history. Refunds keep the
  pricelist of the line they give back.
* The access only narrows who chooses: *Only Managers Change the Pricelist of
  a Line* and *Price Control* still apply.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

Elegir la lista de precios de una línea cambia su precio: solo lo hacen los
empleados con el acceso **Cambiar el precio**. El manual completo en
español (PDF) está en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
