---
title: Preparation Display Translation Fix
subtitle: The time filter of the kitchen display in Spanish: Ahora, Hoy, Mañana and Próximos días instead of Now, Today, Tomorrow and Next days.
edition: Enterprise
---

## Overview

The preparation display of Odoo 19 (the kitchen screen) writes some of its texts inside its code, where the translations of Odoo never reach. In a Spanish interface, the time filter of the side panel stays in English: *Now*, *Today*, *Tomorrow* and *Next days*.

This free module shows those labels in the language of the user of the screen. It changes nothing else: the filter keeps the same orders as before.

| Before | With the module (Spanish) |
|---|---|
| Now | Ahora |
| Today | Hoy |
| Tomorrow | Mañana |
| Next days | Próximos días |

## Requirements and installation

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | **Enterprise only** (on premise or Odoo.sh): the preparation display is an Enterprise feature |
| Required apps | The preparation display of the point of sale (`pos_enterprise`, of Odoo Enterprise) and the free *POS Translation Fix* |
| Languages | Spanish (es, es_419, es_PE). Other languages on request. |

It is free, but Odoo Apps does not download it with *POS Translation Fix*: download it together with it. Once it is among your modules, it **installs by itself** when the preparation display and *POS Translation Fix* are both installed. If they already were before it arrived, install it by hand: copy the module folder into your custom addons path, restart the server, and in <span class="menu">Apps</span> click <span class="menu">Update Apps List</span>, search for **POS Preparation Display Translation Fix** and click <span class="menu">Activate</span>.

There is nothing to set up. The screen uses the language of the user who opens it: set the user language to Spanish in <span class="menu">Settings › Users</span> (or in their preferences).

## On the kitchen display

Open a preparation display and the side panel (the icon at the left of the top bar). The time filter shows its labels in Spanish, each with the number of orders:

![The time filter of the Bar display in Spanish](images/en/01_time_filter.png)

The filter works as before. **Hoy** keeps the orders of today:

![Hoy selected](images/en/02_today.png)

The screenshots come from a Spanish interface, the only one where the module changes anything.

## Frequently asked questions

**Does it change the orders the filter keeps?**
No. Only the labels are translated.

**Why are these texts not translated by Odoo?**
The preparation display of Odoo 19 builds them in its code, outside the translation files.

**Does it work with Odoo Community?**
No. The preparation display is part of Odoo Enterprise.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can. Customizations on request.
