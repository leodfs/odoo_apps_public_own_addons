---
title: Consolidated PDF Reports
subtitle: Lets other modules print the selected records as one single document instead of one per record.
edition: Community and Enterprise
---

## Introduction

When several records are printed at once, Odoo handles the PDF as a set of documents, one per record: each record starts a document with its own header and, if the report saves its PDF, each part is saved as an attachment of its record. A record that already has its PDF saved is taken from the attachment and not rendered again.

Some reports, however, must present all the records together: a summary, a list or a ticket that gathers several records with overall totals. This technical module lets other modules declare such reports. For them:

- all the selected records are presented in **one single document**, sorted by ID;
- the report template receives **every record at once**, even if one has a saved PDF, so it can show them as a continuous list and compute totals;
- the document is linked to the **first record** (the lowest ID), so reports that save their PDF as an attachment keep working.

All the other reports keep Odoo's behaviour. The module changes no report by itself: it is installed with the modules that use it.

![Three sessions printed with a standard report (three documents) and with a declared report (one single document with the total). Diagram: the module has no screens of its own.](images/en/01_consolidated.png)

### What it includes

| Feature | What it does |
|---|---|
| Declared reports | A method other modules extend to declare their consolidated reports. |
| One single document | The selected records are presented together, in one PDF, sorted by ID. |
| Every record in the template | The template receives the whole selection in `docs`, for continuous lists and totals. |
| Attachments | The consolidated document is saved on the first record when the report saves its PDF. |
| Nothing else changes | Reports that are not declared print as in Odoo. |

### Who it is for

For those who install modules that use it (it is installed with them) and for developers who need a PDF report that gathers several records in a single document.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 18.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | None |
| Used by | *POS Session Report Ticket* (Point of Sale): its grouped ticket prints several sessions in one document. That module is not required. |
| License | LGPL-3, free. Part of the code is adapted from Odoo (© Odoo S.A., LGPL-3). |
| Languages | No texts of its own: nothing to translate. |

### Installation

It is installed automatically with the modules that depend on it. It can also be installed alone from <span class="menu">Apps</span> (search for **Base Multi Records Report**), but it changes nothing until a module declares a report.

## Configuration

There is nothing to configure: no settings, menus or fields. Each module that uses it declares its consolidated reports.

## For developers

### Declaring a consolidated report

Inherit `ir.actions.report` and add the technical name of the report (the field *Template Name*, `report_name`, of the report action) to the list returned by `_get_report_ref_special_multi_records`:

```python
from odoo import models


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _get_report_ref_special_multi_records(self):
        res = super()._get_report_ref_special_multi_records()
        res.append("my_module.report_sessions_summary")
        return res
```

Add the module to the dependencies of your manifest:

```python
"depends": ["olb_base_multi_records_report"],
```

### The template

The template receives in `docs` all the selected records, sorted by ID. Call the document layout once, with the first record as `o`, and loop over `docs` inside the page:

```xml
<template id="report_sessions_summary">
    <t t-call="web.html_container">
        <t t-set="o" t-value="docs[0]"/>
        <t t-call="web.external_layout">
            <div class="page">
                <h2>Sessions summary</h2>
                <table class="table table-sm">
                    <tr t-foreach="docs" t-as="session">
                        <td t-out="session.name"/>
                        <td class="text-end" t-out="session.total_payments_amount"/>
                    </tr>
                </table>
                <p>Total: <t t-out="sum(docs.mapped('total_payments_amount'))"/></p>
            </div>
        </t>
    </t>
</template>
```

This way the document has a single header, and its part marked with the first record matches the record it is linked to (what Odoo requires to save the PDF as an attachment).

### How it works

| | Report not declared | Declared report |
|---|---|---|
| Documents | One per record | One for all |
| Records the template receives | Those without a saved PDF | All the selected ones, sorted by ID |
| Attachment (if the report saves its PDF) | One on each record | One, on the first record |

## Limitations

- To consolidate, the module takes over Odoo's step that prepares the PDFs (`_render_qweb_pdf_prepare_streams`) for every report, with the same code as Odoo 18 for the reports that are not declared. If another module also changes that step, test them together.
- If a declared report reuses the saved PDF (*Reload from Attachment*), the document saved on the first record is returned as it is, even for another selection.

## FAQ

**Does it change my current reports?**
No. Only the reports a module declares are consolidated; the others print as in Odoo.

**Why is it installed if I did not install it?**
A module that uses it installed it, for example *POS Session Report Ticket*.

**Can it be uninstalled?**
Only together with the modules that depend on it.

**Does it work with Odoo Community?**
Yes.

## Support

For questions or help with the module, write to **{{support}}**. Tell us your Odoo version and edition and, if you can, attach a screenshot. Customizations on request.
