================================
POS Order Line Pricelist Channel
================================

Bridge between *POS Order Line Pricelist* and *POS Pricelist Channel*: a
pricelist marked **Only Sell Its Products** is offered as the pricelist of a
line only for the products its rules in force reach, at the register (also
offline) and on the server.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Point of Sale app; *POS Order Line Pricelist* and *POS Pricelist Channel*

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

It installs itself when both modules are installed. To install it by hand,
copy the ``olb_pos_order_line_pricelist_channel`` folder into your custom addons
path (or your Odoo.sh repository), restart the server, then in **Apps** click
**Update Apps List**, search for *POS Order Line Pricelist Channel* and click
**Activate**.

Configuration
=============

None of its own: **Pricelist per Line** and **Sell only what the pricelist
allows** on the point of sale, **Only Sell Its Products** on the pricelist.
Reload the register after a change.

Usage
=====

* The comparison of a line leaves out the pricelists that do not sell its
  product.
* A line that reaches the server with such a pricelist keeps its price, loses
  the pricelist, and the order notes it in its history.
* The pricelist of the order still decides the products and payment methods
  of the order.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

Una lista de precios con **Solo vender sus productos** se ofrece como lista de
una línea solo para los productos que vende, en la caja y en el servidor. El
manual completo en español (PDF) está en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
