---
title: Screens per Country
subtitle: Show the fields of a localization only to the companies of its country.
edition: Community and Enterprise
---

## Overview

Localization modules add fields that only make sense for one country, such as the Peruvian classification of the accounts for the trial balance. In a database with companies in several countries, showing those fields to every company only clutters the screens and leaves users wondering what to fill in.

This technical module adapts the screens to the country of the company the user is working in. The modules built on it declare which fields belong to which countries, and the forms, lists and kanban cards of other companies do not show them. It does nothing on its own: it is installed with the modules that use it.

### What you get

| Feature | What it does |
|---|---|
| Forms and kanban | The fields of another country are hidden. |
| Lists | Their columns are removed, and they are not offered among the optional columns either. |
| Company switcher | Changing the active company shows the screens of the new company's country. |
| Nothing to set up | The modules that use it declare their fields; there is no configuration. |

### Who it is for

Groups with companies in more than one country, and partners who build localization modules and want their fields to stay out of the way of the other countries.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 18.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | None |
| Languages | English, Spanish |

### Installation

It is installed automatically with the modules that depend on it, such as the Peruvian trial balance. It can also be installed alone from <span class="menu">Apps</span>, but it changes nothing until a module uses it.

## Configuration

There is nothing to configure. What decides what each user sees is the **Country** of the company they are working in, set on the company: <span class="menu">Settings › Users &amp; Companies › Companies</span>, field **Country** of the address. A company without a country sees none of the fields declared for a country.

## How it looks

The example database has a Peruvian company, Andes Outdoor S.A.C., and a US one, Summit Outdoor Co., and the Peruvian trial balance installed. That module declares two fields of the accounts for Peru: **Tipo (EERR) de la cuenta** and **Tipo (EERR) efectivo**.

### The account form

In the Peruvian company, the form of an account shows the two Peruvian fields, below Group:

![Account 6011000 Merchandise of Andes Outdoor S.A.C., the active company in the top right, with the fields Tipo (EERR) de la cuenta (empty) and Tipo (EERR) efectivo (Resultado por naturaleza) below Group 60 PURCHASES](images/en/01_country_company.png)

After switching to the US company in the top right, the form of an account of that company does not show them: Companies comes right after Group.

![Account 443000 Cash Discount Loss of Summit Outdoor Co., the active company in the top right: Group is followed by Companies, without the Peruvian fields](images/en/02_other_company.png)

### The chart of accounts list

In lists the module goes further: the column is removed from the view. In the Peruvian company, <span class="menu">Accounting › Configuration › Chart of Accounts</span> offers the two Peruvian columns among the optional columns, and they can be shown:

![The chart of accounts of Andes Outdoor S.A.C.: the optional columns menu offers Tipo (EERR) de la cuenta, checked and shown as a column, and Tipo (EERR) efectivo](images/en/03_list_country.png)

In the US company, the same list does not offer them at all:

![The chart of accounts of Summit Outdoor Co.: the optional columns menu lists Group, Non Trade, Default Taxes, Tags and Allowed Journals, without the Peruvian columns](images/en/04_list_other.png)

## Worked examples

### Case 1. A user who works for both companies

A user with access to both companies opens the chart of accounts in Andes Outdoor S.A.C. and adds the column *Tipo (EERR) de la cuenta* to classify the accounts. Then they switch to Summit Outdoor Co. in the company switcher: the same menu opens the chart of accounts without the Peruvian column, and in the account forms Group is followed by Companies. Switching back to Andes Outdoor S.A.C. shows the column again.

### Case 2. Several companies selected at once

When the user ticks several companies in the switcher, the screens follow the **active** one, the company shown in the top right. With Andes Outdoor S.A.C. active and Summit Outdoor Co. also ticked, the Peruvian fields are shown, also on the US accounts listed.

## Good to know

- **Only the screens change.** The fields keep their values; searches, filters, exports and reports are not affected.
- **What is hidden is decided by the module that declares the fields**, not by this one. Fields a module does not declare are always shown.
- **The views are prepared once per company** and kept in cache, so switching companies costs nothing after the first time.
- **Studio or view customizations** made on these views keep working: the module only adds the invisibility at the moment the view is loaded.

## Frequent errors and how to fix them

| Problem | Cause | Solution |
|---|---|---|
| A Peruvian company does not see the Peruvian fields. | The company has no Country, or a different one. | Set Peru as Country of the company's address. |
| The fields show in a company of another country. | Several companies are selected and the active one is Peruvian. | Make the other company the active one. |

## For developers

A module declares its fields in `_get_view` of the model:

```
@api.model
def _get_view(self, view_id=None, view_type='form', **options):
    arch, view = super()._get_view(view_id, view_type, **options)
    tags = [('field', 'l10n_pe_type_group')]
    countries = [self.env.ref('base.pe')]
    return self._tags_invisible_per_country(arch, view, view_type, tags, countries)
```

| Argument | What it takes |
|---|---|
| `tags` | A list of `(tag, name)` pairs, such as `('field', 'vat')`, `('group', 'extra_info')` or `('page', 'legal')`. Each pair matches every element `//tag[@name='name']` of the view. Entries that are not pairs are ignored. |
| `countries` | A list of `res.country` records. If the active company's country is in it, the view is returned unchanged. |

In forms and kanban views the elements get `invisible="1"`; in lists, `column_invisible="True"`. Other view types are not changed. An empty list of tags or countries leaves the view unchanged. The cache key of the views includes the company, so each company gets its own version.

## FAQ

**Does it hide data from users of other countries for security?**
No. It is a display adaptation, not an access right. Use record rules or groups to restrict access.

**Does it work with Odoo Community?**
Yes. It only depends on the base module.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
