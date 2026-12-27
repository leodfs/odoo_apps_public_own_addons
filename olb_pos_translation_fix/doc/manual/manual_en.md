---
title: POS Translation Fix
subtitle: The point of sale texts that Odoo leaves in English, shown in the language of the cashier.
edition: Community and Enterprise
---

## Overview

Some texts of the point of sale of Odoo 19.0 stay in English whatever the language of the cashier. Odoo writes them inside code where its translations never reach, or leaves them out of its translation files. In a shop that works in Spanish, cashiers see *No orders found*, *: Add* or *out* in the middle of screens that are otherwise in Spanish, and the same English words end up in the session log and in the labels of the cash statement.

This module makes those texts translatable and ships their Spanish translation. It changes no behaviour of the point of sale: same buttons, same amounts, same records. Once it is among your modules, it installs by itself with the point of sale.

### What you get

| Where | Odoo shows | With the module (Spanish) |
|---|---|---|
| List of orders, when it is empty | Loading..., No orders found | Cargando..., No se encontraron órdenes |
| Title of the note window of a line | Linterna de camping: Add Nota | Linterna de camping: Agregar Nota |
| Lot or serial number icon of a line (tooltip) | Valid product lot, Invalid product lot | Lote de producto válido, Lote de producto no válido |
| E-mail field of the receipt screen | e.g. john.doe@mail.com | p. ej., juan.perez@correo.com |
| Cash in and out: notification | Se realizo un pago en efectivo out de $ 15,00 con éxito. | Se registró correctamente una salida de efectivo de $ 15,00. |
| Cash in and out: printed receipt | EFECTIVO OUT | SALIDA DE EFECTIVO |
| Cash in and out: session log | Efectivo out - Importe: $ 15,00 | Salida de efectivo - Importe: $ 15,00 |
| Cash in and out: label of the cash statement line | Tienda Centro/00001-out-Movilidad | Tienda Centro/00001-Salida de efectivo-Movilidad |

A cash in is even worse without the module: Odoo translates the bare word *in* as the Spanish preposition *en*.

### Who it is for

Every point of sale that works in Spanish (es, es_419, es_PE), or in another language once its translation is added.

## Requirements and installation

### Compatibility

| | |
|---|---|
| Odoo version | 19.0 |
| Edition | Community and Enterprise (on premise or Odoo.sh) |
| Required apps | Point of Sale |
| Languages | Spanish (es, es_419, es_PE). Other languages on request. |
| Price | Free |

### Installation

<ol class="steps">
<li>Copy the module folder into your custom addons path (or add it to your Odoo.sh repository).</li>
<li>Restart the Odoo server.</li>
<li>Go to <span class="menu">Apps</span>, click <span class="menu">Update Apps List</span>, search for <strong>POS Translation Fix</strong> and click <span class="menu">Activate</span>. Once it is in your addons path, it installs by itself with the Point of Sale. Its free parts, <em>POS Restaurant Translation Fix</em> (restaurant) and <em>POS Preparation Display Translation Fix</em> (preparation display), do not come with the point of sale either: download them too if you use those apps; they install themselves as soon as they are in your addons path.</li>
<li>Make sure Spanish is active (<span class="menu">Settings › Languages</span>): the translations of the module load into every active language they cover.</li>
<li>Reload the point of sale in the browser of each till, so it loads the new texts.</li>
</ol>

### What the installation creates

Nothing in the database: no menu, no setting, no model, no access right, no scheduled action and no report. The module only adds the translated texts and the screen changes that let them be translated. Uninstalling it brings back the native texts.

## How it works

The point of sale shows its texts in the language of the Odoo user who opens it. Odoo translates a text only when it is written as a translatable text and it appears in the translation files. The texts in the table above fail one of the two conditions: some are written as code (the empty list of orders, the lot tooltip, the e-mail example), some are glued from pieces (the note title, the cash move type) and some are missing from the translation files. The module rewrites each of them as one translatable text and adds its translation. Odoo's translations of the rest of the point of sale are not touched.

There is nothing to configure: if the language of the user is Spanish, the cashier sees the texts in Spanish.

## What the cashier sees

The screenshots come from a demo point of sale in Spanish, *Tienda Centro*, with the cashier Martín Salazar.

### 1. The list of orders

<ol class="steps">
<li>Click <strong>Órdenes</strong> at the top of the register.</li>
<li>Search for something that matches no order.</li>
</ol>

The empty list says **No se encontraron órdenes**; while the orders are being loaded from the server it says **Cargando...**.

![The list of orders when nothing matches: No se encontraron órdenes](images/en/02_no_orders.png)

### 2. The note of a line

<ol class="steps">
<li>Add a product to the order (here a camping lantern, <em>Linterna de camping</em>).</li>
<li>Click <strong>Nota</strong>.</li>
</ol>

The title of the window names the product and the button: **Linterna de camping: Agregar Nota**. Odoo builds it from the product name and an English *: Add*. When no line is selected, the title is **Agregar** followed by the name of the button.

![The note window of a line: Linterna de camping: Agregar Nota](images/en/05_line_note.png)

### 3. The lot or serial number of a line

For a product tracked by lot or serial number, the line of the order shows a list icon, green when the lot is valid and red when it is missing or wrong. Its tooltip (hold the mouse over it) says **Lote de producto válido** or **Lote de producto no válido**.

### 4. The receipt sent by e-mail

After the payment, the receipt screen has a field to send the receipt by e-mail. Its example address is **p. ej., juan.perez@correo.com**.

![The receipt screen: the e-mail field with its example address translated](images/en/04_receipt_email.png)

### 5. Cash in and out

<ol class="steps">
<li>Open the menu <strong>☰</strong> of the register and click <strong>Entrada/salida de efectivo</strong>.</li>
<li>Choose <strong>Entrada de efectivo</strong> or <strong>Salida de efectivo</strong>, type the amount and the reason, and click <strong>Confirmar</strong>.</li>
</ol>

![A cash out of $ 15 with the reason Movilidad](images/en/03_cash_out.png)

The type of the move is now one translated text everywhere it appears:

| Where | What it says |
|---|---|
| Notification at the till | Se registró correctamente una salida de efectivo de $ 15,00. |
| Printed receipt of the move (with a receipt printer) | SALIDA DE EFECTIVO, then the amount and the reason. Odoo's own *EFECTIVO* before the type is removed, since the type already says it. |
| Log of the session (chatter of the session in <span class="menu">Point of Sale › Orders › Sessions</span>) | Caja registradora abierta (Salida de efectivo - Importe: $ 15,00) |
| Label of the cash statement line (in the *Details* of the cash moves and in Accounting) | Tienda Centro/00001-Salida de efectivo-Movilidad |

![The notification after the cash out](images/en/07_cash_out_done.png)

![The session log, with the cash out written in Spanish](images/en/10_session_log.png)

A move of zero is not recorded, and the till says so in Spanish: **Se ignora la entrada/salida de efectivo de $ 0,00.**

![A cash move of zero is ignored](images/en/09_cash_ignored.png)

A cash in works the same way, with **Entrada de efectivo**.

## Reference

| Item | Value |
|---|---|
| Access rights | None. Every user of the point of sale sees the translated texts. Who may make a cash move is decided by Odoo, as before. |
| Settings | None. |
| Scheduled actions, reports, wizards | None. |
| Errors raised | None. The module adds no check; its only messages are the two cash move notifications above. |
| Translation files | Spanish of Spain, Latin America and Peru (12 texts each). |
| Offline | The texts are part of the point of sale files, so they are translated offline too. The statement line and the session log are written when the till reaches the server, as without the module. |

The cash move window keeps every native step (statement line, session log, receipt, notification); only the texts change.

## Frequently asked questions

**Does it change how the point of sale works?**
No. It only makes texts translatable; buttons, amounts, receipts and records work as before.

**I installed it and still see English.**
Reload the point of sale in the browser (the till keeps its files in cache), check that Spanish is active and that the Odoo user who opens the point of sale has Spanish as language. If Spanish was activated after the module, update its translations in <span class="menu">Settings › Languages</span>.

**The old cash moves still say "out".**
The labels already written are not changed; the moves made after installing the module get the translated type.

**Can you add my language?**
Yes. The texts are now translatable like any other: we can add the translation of your language on request.

**Does it work with Odoo Community?**
Yes. It only needs the Point of Sale app.

## Support

For questions or help with the module, write to **{{support}}**. Please include your Odoo version and edition, and a screenshot if you can.
