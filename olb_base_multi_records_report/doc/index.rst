=========================
Base Multi Records Report
=========================

A technical module that lets other modules declare PDF reports printed as
one single document for all the selected records, instead of one document
per record. Free, LGPL-3.

Requirements
============

* Odoo 18.0 Community or Enterprise (on premise or Odoo.sh)
* Only the ``base`` module

Installation
============

It is installed automatically with the modules that use it, such as *POS
Session Report Ticket*. Alone, it changes nothing.

For developers
==============

Inherit ``ir.actions.report`` and add the ``report_name`` of your report to
``_get_report_ref_special_multi_records()``::

    def _get_report_ref_special_multi_records(self):
        res = super()._get_report_ref_special_multi_records()
        res.append("my_module.report_sessions_summary")
        return res

For a declared report:

* all the selected records are rendered together, in one document, sorted
  by ID, and the template receives every record in ``docs``;
* the document is linked to the first record (lowest ID), so reports that
  save their PDF as an attachment keep working;
* the other reports keep the standard Odoo behaviour.

Part of ``models/ir_actions_report.py`` is adapted from Odoo (Copyright
Odoo S.A., LGPL-3). The manual (English and Spanish, PDF) is in
``doc/manual``.

Español
=======

Módulo técnico: los informes que otro módulo declare se imprimen como un
solo documento con todos los registros seleccionados. Lo usa *POS Session
Report Ticket*. El manual en español (PDF) está en ``doc/manual``.

Support
=======

Write to l30dfs@gmail.com with your Odoo version.
