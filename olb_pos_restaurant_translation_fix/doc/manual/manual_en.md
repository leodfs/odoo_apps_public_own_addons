---
title: POS Restaurant Translation Fix
subtitle: The restaurant texts that Odoo 19 leaves in English, shown in the language of the cashier.
edition: Community and Enterprise
---

## Overview

Two texts of the restaurant of the point of sale of Odoo 19.0 stay in English whatever the language of the cashier: the label of the guests on the kitchen ticket (*Guest:*) and the back button of the bill splitting screen (*Back*). Odoo writes them inside code, where its translations never reach.

This free module, the restaurant part of *POS Translation Fix*, makes those texts translatable and ships their Spanish translation. It changes no behaviour: the kitchen ticket and the bill splitting work as before. It installs by itself when the restaurant and *POS Translation Fix* are installed, as long as it is among your modules: download it too.

### What you get

| Where | Odoo shows | With the module (Spanish) |
|---|---|---|
| Guests on the kitchen ticket | Guest: 4 | Comensales: 4 |
| Back button of the bill splitting screen | Back | Regresar |

### Who it is for

Restaurants, cafés and bars that work in Spanish with the point of sale, its kitchen tickets and the bill splitting.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale with the restaurant (`pos_restaurant`) |
| Required modules | *POS Translation Fix*, of the same publisher |
| Languages | Spanish (es, es_419, es_PE). Other languages on request. |
| Price | Free |

### Installation

<ol class="steps">
<li>Copy the module folder and <em>POS Translation Fix</em> into your custom addons path (or add them to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span> and click <span class="menu">Update Apps List</span>. Odoo Apps does not download it with <em>POS Translation Fix</em>: download it together with it. Once it is among your modules, it installs by itself once the restaurant and <em>POS Translation Fix</em> are installed; otherwise search for <strong>POS Restaurant Translation Fix</strong> and click <span class="menu">Activate</span>.</li>
<li>Make sure Spanish is active (<span class="menu">Settings › Languages</span>).</li>
<li>Reload the point of sale in the browser of each till, so it loads the new texts.</li>
</ol>

### What the installation creates

Nothing in the database: no menu, no setting, no model, no access right. Uninstalling it brings back the native texts.

## What the cashier sees

The screenshots come from a demo restaurant in Spanish, *La Ribera*. As in *POS Translation Fix*, they are the same in this English manual, because the module only changes what a Spanish-speaking cashier sees.

### 1. The guests on the kitchen ticket

When a table with guests is sent to the kitchen (**Ordenar**), the kitchen ticket prints the guests as **Comensales: 4**. It is the ticket of every preparation printer, and of the kitchen orders previewed at the register.

![The kitchen ticket of table 2 with Comensales: 4](images/en/02_kitchen_guests.png)

### 2. The back button of the bill splitting

With **Allow Bill Splitting** enabled on the point of sale, the menu **⋮** of a table offers **Dividir**. The button that goes back to the order, at the top left, reads **Regresar**. On small screens Odoo shows only its arrow, as before.

![The bill splitting screen with the button Regresar](images/en/03_split_back.png)

## Reference

| Item | Value |
|---|---|
| Access rights, settings, scheduled actions, reports | None. |
| Translation files | Spanish of Latin America and Peru: *Comensales:*, *Regresar*. Spanish of Spain: *Comensales:*, *Atrás*. |
| Offline | The texts are part of the point of sale files, so they are translated offline too. |

## Frequently asked questions

**Does it change the kitchen ticket?**
Only the label of the guests. The rest of the ticket is Odoo's.

**I installed it and still see English.**
Reload the point of sale in the browser (the till keeps its files in cache), check that Spanish is active and that the Odoo user who opens the point of sale has Spanish as language.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
