======================
POS Settle Due Reprint
======================

In 19.0 Odoo creates settlements and deposits with a line and reprints
them natively. The settlements and deposits made in 18.0 (``pos_settle_due``,
Odoo Enterprise) have no product lines: after the migration the order list
leaves them out and cannot print their receipt again. This module lists
them and adds **Details** and **Print Receipt**.

Requirements
============

* Odoo 19.0 **Enterprise** (on premise or Odoo.sh)
* Point of Sale with the Customer Account payment method; ``pos_settle_due``
  (Odoo Enterprise) is installed with the module

Installation
============

#. Copy the ``olb_pos_settle_due_reprint`` folder into your custom addons path,
   or add it to your Odoo.sh repository, and restart the server.
#. Go to **Apps**, click **Update Apps List**, search for *POS Settle Due
   Reprint* and click **Activate**.

Configuration
=============

None: it works on every point of sale once installed. Reload the open
points of sale.

Usage
=====

* At the till, open **Orders** and choose the filter **Paid**: the paid
  orders without lines are listed and found by reference or customer.
* Selected, the order shows its customer, its reference and its amount,
  with **Details** and **Print Receipt**.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

En 19.0 los cobros nuevos ya tienen una línea. El módulo sirve para los
cobros y depósitos sin líneas que vienen de 18.0: los vuelve a mostrar en
**Órdenes** (filtro *Pagado*) para reimprimir su recibo. Requiere Odoo
Enterprise. El manual completo en español (PDF) está en ``doc/manual``.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
