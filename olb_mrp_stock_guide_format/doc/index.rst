======================
MRP Stock Guide Format
======================

The components of each kit grouped under the kit on the printed remission guide, as on
Odoo's delivery slip. Free: download it with Stock Guide Format and it installs by
itself when Manufacturing is there.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Inventory and Manufacturing
* Modules of the delivery guide family it needs: Stock Guide Format
* Free. Installed by itself with the modules it links (Stock Guide Format) when it is
  among your modules: download it too

Installation
============

#. Download it together with the modules it links: Odoo Apps does not include it with
   them. Copy the ``olb_mrp_stock_guide_format`` folder into your custom addons path, or add
   it to your Odoo.sh repository, next to the modules it links, and restart the server.
#. Odoo installs it by itself when the last of the modules it links is installed. If
   they were already installed, go to **Apps**, click **Update Apps List**, search for
   *MRP Stock Guide Format* and click **Activate**.

Usage
=====

* **Kit sections**: On the printed guide, the components of each kit follow a line with
  the name of the kit, with their quantities (and their lot or serial number when the
  guide prints them).
* **Other products**: The products that are not part of a kit follow under *Products not
  associated with a kit*.
* **Packages**: When the transfer uses packages, the components packed in a box stay in
  the section of their box; only the kits left out of the boxes get a kit section. Each
  component is printed once.
* **Installed by itself**: Download it with Stock Guide Format (Odoo Apps does not add
  it): Odoo installs it when Manufacturing and Stock Guide Format are both installed;
  nothing to configure.

A user manual with screenshots is included in ``doc/manual`` (English and Spanish, PDF).

Español
=======

Los componentes de cada kit agrupados bajo el kit en la guía de remisión impresa, como
en el recibo de entrega de Odoo. Gratuito: descárguelo con Stock Guide Format y se
instala solo cuando está Manufactura.
El módulo está traducido al español (es, es_419, es_PE). El manual completo en español
(PDF) está en ``doc/manual``.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a screenshot of the issue.
