======================================
POS Minimum Price Control - Self-Order
======================================

Technical bridge, installed by itself with *POS Minimum Price Control* and the
self-order of the point of sale (*pos_self_order*). The kiosk and the mobile menu load
the products without signing in: this module leaves the minimum prices of the products
out of what they load, so customers and visitors never see them. The registers of the
company still load them (they need them to work without connection), and the minimum
prices stay readable by the internal users only.

Orders of the kiosk and the mobile menu are priced by the server: they are never
refused, neither at the register nor by the server, whoever pays them; an order below
the minimum is always marked and its review is scheduled for the responsible of the
point of sale.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Point of Sale and its self-order (``pos_self_order``)
* Modules: POS Minimum Price Control

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

Nothing to configure. See the manual of *POS Minimum Price Control*.

Español
=======

Puente técnico que se instala solo con *Control de precio mínimo en el Punto de venta* y
el autopedido del punto de venta (*pos_self_order*): el quiosco y el menú móvil, abiertos
a cualquiera, no cargan los precios mínimos de los productos; las cajas de la empresa sí.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Olbrix · l30dfs@gmail.com
