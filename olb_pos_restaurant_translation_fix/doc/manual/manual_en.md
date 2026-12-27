---
title: POS Restaurant Translation Fix
subtitle: The restaurant text that Odoo 18 leaves in English, shown in the language of the cashier.
edition: Community and Enterprise
---

## Overview

When the floor plan of a restaurant is edited at the till, removing a floor asks for confirmation in a window whose title Odoo 18.0 writes in English, *Removing floor Terrace*, whatever the language of the cashier. Odoo builds that title inside the code, where its translations never reach.

This free module, the restaurant part of *POS Translation Fix*, makes that title translatable and ships its Spanish translation. It changes no behaviour: the window, its buttons and the removal of the floor work as before. It installs by itself when the restaurant and *POS Translation Fix* are installed, as long as it is among your modules: download it too.

### What you get

| Where | Odoo shows | With the module (Spanish) |
|---|---|---|
| Title of the window that confirms the removal of a floor | Removing floor Terraza | Eliminar el piso Terraza |

### Who it is for

Restaurants, cafés and bars that work in Spanish with the point of sale and its floor plan.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 18.0 |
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
<li>Reload the point of sale in the browser of each till, so it loads the new text.</li>
</ol>

### What the installation creates

Nothing in the database: no menu, no setting, no model, no access right. Uninstalling it brings back the native text.

## What the cashier sees

The screenshot comes from a demo restaurant in Spanish, *La Ribera*, with the floors *Salón* and *Terraza*. As in *POS Translation Fix*, it is the same in this English manual, because the module only changes what a Spanish-speaking cashier sees.

<ol class="steps">
<li>At the till, open the menu <strong>☰</strong> and choose <strong>Editar mapa</strong> (<em>Edit Plan</em>).</li>
<li>Select the floor (<em>Terraza</em>) and click the trash button of the floor.</li>
<li>The confirmation window is titled <strong>Eliminar el piso Terraza</strong>. Odoo's own message below it is not changed.</li>
</ol>

![The confirmation of the removal of the floor Terraza, with its title in Spanish](images/en/01_remove_floor.png)

## Reference

| Item | Value |
|---|---|
| Access rights, settings, scheduled actions, reports | None. |
| Translation files | Spanish of Latin America and Peru: *Eliminar el piso %s*. Spanish of Spain: *Eliminar la sala %s*, the word Odoo uses there for a floor. |
| Odoo 19 | Odoo 19 translates this title itself; the 19.0 version of the module covers other restaurant texts. |

## Frequently asked questions

**Does it change how the floor plan works?**
No. Only the title of the window.

**I installed it and still see English.**
Reload the point of sale in the browser (the till keeps its files in cache), check that Spanish is active and that the Odoo user who opens the point of sale has Spanish as language.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
