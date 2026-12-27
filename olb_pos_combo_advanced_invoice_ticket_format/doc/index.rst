==========================================
POS Combo Advanced - Invoice Ticket Format
==========================================

With *POS Combo Advanced*, a combo is invoiced at its own price with its
choices at 0. This free bridge leaves those choices out of the 80 mm invoice
ticket of *Invoice Ticket Format*: the combo and its charged choices stay.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* *POS Combo Advanced* and *Invoice Ticket Format*

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

The module installs by itself when both modules are installed (or install it
from **Apps**). The setting starts unchecked: the ticket does not change.

Configuration
=============

In **Point of Sale > Configuration > Settings**, section *Bills & Receipts*,
check **Hide Combo Components on Invoice** on the point of sale.

Usage
=====

Print the invoice with **Print > Ticket Invoices**: the choices invoiced at 0
of the combos of the order are left out. The invoice, its journal entries,
the A4 format and the stock keep every line.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

Marca **Ocultar componentes del combo en la factura** en la sección
*Facturas y recibos* del punto de venta: el ticket de factura deja fuera las
opciones del combo facturadas a 0. El manual completo en español (PDF) está en
``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
