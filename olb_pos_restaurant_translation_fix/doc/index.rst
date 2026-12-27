==============================
POS Restaurant Translation Fix
==============================

The restaurant texts that Odoo 19 leaves in English, made translatable and
translated into Spanish. The restaurant part of *POS Translation Fix*. Free.

Requirements
============

* Odoo 19.0 Community or Enterprise (on premise or Odoo.sh)
* Point of Sale app with the restaurant (``pos_restaurant``)
* ``olb_pos_translation_fix``

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

#. Copy the ``olb_pos_restaurant_translation_fix`` folder and
   ``olb_pos_translation_fix`` into your custom addons path, or add them to your
   Odoo.sh repository, and restart the server.
#. Go to **Apps** and click **Update Apps List**. It installs by itself when
   the restaurant and *POS Translation Fix* are installed.
#. Reload the point of sale in the browser of each till.

Configuration
=============

None. The cashier sees the texts in Spanish when the Odoo user has Spanish as
language.

Usage
=====

* The guests on the kitchen ticket: *Guest:* becomes *Comensales:*.
* The back button of the bill splitting screen: *Back* becomes *Regresar*.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

Los comensales de la comanda y el botón para regresar de la división de
cuenta salen en español. El manual completo en español (PDF) está en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
