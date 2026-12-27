===========================================
POS Preparation Display Kitchen Analysis HR
===========================================

The kitchen analysis by employee: each kitchen order shows the employee who
sent it from the till, with a search and a grouping by employee.

Requirements
============

* Odoo 19.0 **Enterprise** (on premise or Odoo.sh)
* *POS Preparation Display Kitchen Analysis* and the employee login
  (``pos_hr``)

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

It installs by itself when *POS Preparation Display Kitchen Analysis* and
the employee login of the point of sale (``pos_hr``) are both installed. To
install it by hand:

#. Copy the ``olb_pos_hr_preparation_display_kitchen_analysis`` folder into
   your custom addons path, or add it to your Odoo.sh repository, and restart
   the server.
#. Go to **Apps**, click **Update Apps List**, search for *POS Preparation
   Display Kitchen Analysis HR* and click **Activate**.

Usage
=====

In **Point of Sale > Orders > Kitchen** (Kitchen Orders, Stage History and Average Time per Stage), the field
*Responsible Employee* and the grouping **Employee**.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

En **Punto de venta > Órdenes > Cocina** (Pedidos de cocina, Historial de etapas y Tiempo promedio por etapa), el
empleado que envió cada pedido y la agrupación **Empleado**. Requiere Odoo
Enterprise. El manual completo en español (PDF) está en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
