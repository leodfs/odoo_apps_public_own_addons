============================
POS Restaurant Ticket Format
============================

Prints the guests, the floor and the table of a restaurant order on its
invoice ticket (*Invoice Ticket Format*). Free.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Point of Sale app with the restaurant (``pos_restaurant``) and Invoicing
* ``olb_pos_ticket_format`` (and its dependencies, among them
  ``olb_invoice_ticket_format``)

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

#. Copy the ``olb_pos_restaurant_ticket_format`` folder and its required modules
   into your custom addons path, or add them to your Odoo.sh repository, and
   restart the server.
#. Go to **Apps** and click **Update Apps List**. It installs by itself when the restaurant and *POS Ticket Format*
are installed; otherwise search for *POS Restaurant
   Ticket Format* and click **Activate**.

Configuration
=============

None.

Usage
=====

* Invoice an order of the point of sale (**Invoice** at the payment) and
  print its invoice ticket from the invoice (**Ticket Invoices**).
* After the order number, the ticket prints *Number of guests*, *Floor* and
  *Table*, each only when the order has it: a direct sale shows only its
  guests.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

El ticket de factura de una orden del restaurante muestra los comensales, el
piso y la mesa, sin configuración. El manual completo en español (PDF) está
en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
