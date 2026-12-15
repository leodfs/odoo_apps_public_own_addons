===========================
MRP Production Bulk Confirm
===========================

Select the draft manufacturing orders of the day and confirm and plan them in one click.
An order that cannot be confirmed stays in draft with the reason in its chatter, and the
others go on.

Requirements
============

* Odoo 18.0 Community or Enterprise (on premise or Odoo.sh)
* Odoo apps: Manufacturing

Installation
============

#. Copy the ``olb_mrp_production_bulk_confirm`` folder and the folders of the modules it
   needs into your custom addons path, or add them to your Odoo.sh repository, and
   restart the server.
#. Go to **Apps**, click **Update Apps List**, search for *MRP Production Bulk Confirm*
   and click **Activate**.

Usage
=====

* **Confirm and plan button**: A check button above the list of manufacturing orders,
  visible when orders are selected.
* **Server action**: *Actions > Mass validation of manufacturing orders* does the same
  from the list or the form.
* **Drafts only**: Every selected draft order is confirmed and its work orders are
  planned; orders in any other state are left as they are.
* **One order does not stop the others**: An order that cannot be confirmed stays in
  draft, nothing it started to write is kept, and its chatter says why.
* **Result at a glance**: A notification says how many orders were confirmed, how many
  failed and which ones, and how many were not drafts.
* **Trace**: Each confirmed order says *Order confirmed and planned in bulk.* in its
  chatter.

A user manual with screenshots is included in ``doc/manual`` (English and Spanish, PDF).

Español
=======

Seleccione las órdenes de fabricación en borrador del día y confírmelas y planifíquelas
en un clic. Una orden que no se puede confirmar queda en borrador con el motivo en su
chatter, y las demás siguen.
El módulo está traducido al español (es, es_419, es_PE). El manual completo en español
(PDF) está en ``doc/manual``.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a screenshot of the issue.
