===================
Stock Audit Circuit
===================

The free foundation of the stock side of the closing audit: the inventory method of each
company and the purchase circuits of its chart of accounts, measured one by one. The
inventory checks of Stock Audit Inventory build on it.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Inventory with stock valuation (stock_account)
* Modules of the Closing Audit family it needs: Account Audit Engine
* Free. Installed by itself with Account Audit Engine and the stock valuation when it is
  among your modules: download it too

Installation
============

#. Download it together with the modules it links: Odoo Apps does not include it with
   them. Copy the ``olb_stock_audit_circuit`` folder into your custom addons path, or add it
   to your Odoo.sh repository, next to the modules it links, and restart the server.
#. Odoo installs it by itself when the last of the modules it links is installed. If
   they were already installed, go to **Apps**, click **Update Apps List**, search for
   *Stock Audit Circuit* and click **Activate**.

Usage
=====

* **Inventory method**: Perpetual or periodic, company by company, in the Closing Audit
  block of the settings. A periodic company reports the circuit checks as not applicable
  instead of raising its purchases.
* **Stock circuits**: Purchases, change in stock, costs linked to the purchase and stock
  accounts that belong together, declared once per company as account roles. A branch
  uses the circuits of its parent company.
* **ST-01 Stock circuit residue**: What was bought against the change it made to the
  stock, circuit by circuit, explained by cause: count results, receipts without an
  order, revaluations by hand, linked costs not capitalised, bill lines that are not
  goods, receipts against their bills, virtual locations, landed costs and entries by
  hand.
* **ST-10 Stock circuit documents**: The residue of ST-01 taken down to its documents,
  with the reclassifications and the closing adjustments of the order lines it proposes.
* **Inventory checks**: ST-02 and ST-03, ST-04 to ST-09 and ST-11, with Stock Audit
  Inventory, which installs by itself on top of this module.

A user manual with screenshots is included in ``doc/manual`` (English and Spanish, PDF).

Español
=======

La base gratuita del lado de existencias de la auditoría de cierre: el método de
inventario de cada empresa y los circuitos de compras de su plan de cuentas, medidos uno
por uno. Sobre ella se apoyan los chequeos de inventario de Stock Audit Inventory.
El módulo está traducido al español (es, es_419, es_PE). El manual completo en español
(PDF) está en ``doc/manual``.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a screenshot of the issue.
