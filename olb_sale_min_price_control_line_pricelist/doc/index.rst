===========================================
Sale Minimum Price Control - Line Pricelist
===========================================

Technical bridge, installed by itself with *Sales Minimum Price Control* and *Sale Order
Line Pricelist*. When a sales order line is priced with a pricelist of its own, its
minimum price comes from the margin level of that pricelist (or of the sales price level
when the pricelist has none), not from the pricelist of the order. Changing the
pricelist of the line updates its minimum, its net price warning and the control of the
order at once. In restrictive mode, changing the pricelist of a line of a confirmed order
(also by import or API) is controlled like a change of its price.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Sales
* Modules: Sales Minimum Price Control and Sale Order Line Pricelist

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

Nothing to configure. A user manual with screenshots is included in ``doc/manual``
(English and Spanish, PDF).

Español
=======

Puente técnico que se instala solo con *Control de precio mínimo en ventas* y *Sale Order
Line Pricelist*: una línea con su propia lista de precios toma el mínimo del nivel de
margen de esa lista, y cambiar la lista de la línea actualiza su mínimo al instante.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Olbrix · l30dfs@gmail.com
