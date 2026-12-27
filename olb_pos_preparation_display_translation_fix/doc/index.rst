=======================================
POS Preparation Display Translation Fix
=======================================

The time filter of the preparation display (kitchen screen) in the language
of the user: *Ahora*, *Hoy*, *Mañana* and *Próximos días* in Spanish instead
of *Now*, *Today*, *Tomorrow* and *Next days*.

Requirements
============

* Odoo 19.0 **Enterprise** (on premise or Odoo.sh): the preparation display
  (``pos_enterprise``) is part of Odoo Enterprise
* *POS Translation Fix*

Installation
============

Free. Odoo Apps does not download it with the modules it links: download it
together with them. Once it is among your modules, it installs itself.

It installs by itself when the preparation display and *POS Translation Fix*
are both installed. To install it by hand:

#. Copy the ``olb_pos_preparation_display_translation_fix`` folder into your
   custom addons path, or add it to your Odoo.sh repository, and restart the
   server.
#. Go to **Apps**, click **Update Apps List**, search for *POS Preparation
   Display Translation Fix* and click **Activate**.

Usage
=====

Nothing to set up: open the side panel of a preparation display with a user
in Spanish.

A user manual with screenshots is included in ``doc/manual`` (English and
Spanish, PDF).

Español
=======

El filtro de tiempo de la pantalla de cocina se muestra en español: Ahora,
Hoy, Mañana y Próximos días. Se instala solo y no necesita configuración. El
manual en español (PDF) está en ``doc/manual``.

Es gratuito: Odoo Apps no lo descarga con los módulos que enlaza, así que
descárgalo junto con ellos. Ya entre tus módulos, se instala solo.

Support
=======

Write to l30dfs@gmail.com with your Odoo version and a
screenshot of the issue.
