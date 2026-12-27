======================================
Product Purchase Cost History - Kardex
======================================

Bridge between *Product Purchase Cost History* and *Stock Product Cost Change Log*: the
**Cost History** tab of the product gets a **Valuation History** button that opens the
kardex layers of the product, newest first, and a **Valuation Cost Changes** button that
opens the changes of the cost made by hand, as Odoo itself keeps them: the cost history
does not record them again.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Modules: Product Purchase Cost History and Stock Product Cost Change Log

Installation
============

Installed by itself when both modules are installed. If they were already installed, go to
**Apps**, click **Update Apps List**, search for *Product Purchase Cost History - Kardex*
and click **Activate**.

Usage
=====

Open a product, tab **Cost History**, and click **Valuation History** (inventory
managers and users who may read accounting) or **Valuation Cost Changes** (inventory
managers).

A user manual with screenshots is included in ``doc/manual`` (English and Spanish, PDF).

Español
=======

Puente entre el historial de costos de compra y el kardex: un botón **Historial de
valoración** en la pestaña **Historial de costos** del producto abre sus capas del kardex,
y **Cambios del costo de valoración** abre los cambios manuales del costo que guarda Odoo.
Traducido al español (es, es_419, es_PE), con manual en español en ``doc/manual``.

Support
=======

Olbrix · l30dfs@gmail.com
