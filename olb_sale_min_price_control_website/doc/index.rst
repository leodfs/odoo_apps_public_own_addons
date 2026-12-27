====================================
Sale Minimum Price Control - Website
====================================

Bridge installed by itself with *Sale Minimum Price Control* and *eCommerce*.

* The carts the customers open in the online shop are marked *Website Checkout*: they are
  paid at the prices of the shop (set by the company in its pricelists, the customer
  cannot change them), and their checkout is never blocked by the minimum prices.
* A website order confirmed with a line below the minimum gets an activity *Review the
  prices below the minimum* for its salesperson (or the salesperson of the website, or
  the leader of its sales team), with the lines and their minimums.
* A cart changed in the backend by a user not allowed to sell below the minimum (a
  price, a discount, a global discount, a reward, a line added or taken out), or with
  lines brought from another order, loses the mark: it is controlled like any quotation,
  and if it is below the minimum it cannot be paid online until a user allowed approves
  its prices. An abandoned cart of the shop merged by the shop into another one keeps it.
* The mark does not come back by itself, even if the shop prices the cart again (the
  shop cannot tell a price it set from one left by a seller): an approval is the way
  back.
* The mark is written by the shop itself when it creates the cart, never by a client:
  putting a website on an order of the backend does not exempt it.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Sales, eCommerce
* Modules: Sales Minimum Price Control

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

Nothing to configure. A user manual with screenshots is included in ``doc/manual``
(English and Spanish, PDF).

Español
=======

Puente que se instala solo con *Control de precio mínimo en ventas* y *Comercio
electrónico*. Los carritos que los clientes abren en la tienda se pagan a los precios de
la tienda y nunca se bloquean; una orden web confirmada debajo del mínimo genera una
actividad de revisión para su vendedor. Un carrito cambiado en el backend por un usuario
que no puede vender debajo del mínimo, o con líneas traídas de otra orden, se controla
como cualquier cotización y no se paga en línea hasta que se apruebe.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Olbrix · l30dfs@gmail.com
