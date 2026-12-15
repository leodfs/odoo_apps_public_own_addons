---
title: MRP Production Bulk Confirm
subtitle: Seleccione las órdenes de fabricación en borrador del día y confírmelas y planifíquelas en un clic. Una orden que no se puede confirmar queda en borrador con el motivo en su chatter, y las demás siguen.
edition: Community y Enterprise
---

## Descripción general

El planificador prepara por la tarde las órdenes de mañana: un lote de cheddar, las cuñas que hay que cortar, las cajas de regalo que hay que armar. Cada una es un borrador hasta que alguien la abre y hace clic en *Confirmar* y luego en *Planificar*. Con diez órdenes al día son veinte clics, y cuando una orden no se deja confirmar el planificador tiene que recordar cuáles faltan.

Este módulo confirma y planifica una selección completa de una vez. Cada orden se trata por separado: si una falla, queda en borrador con el motivo escrito en su chatter, y el resto de la selección se confirma igual.

### Qué obtiene

| Función | Qué hace |
|---|---|
| Botón Confirmar y planificar | Un botón con un check encima de la lista de órdenes de fabricación, visible cuando hay órdenes seleccionadas. |
| Acción de servidor | *Acciones › Validación masiva de órdenes de fabricación* hace lo mismo desde la lista o el formulario. |
| Solo borradores | Cada orden en borrador seleccionada se confirma y sus órdenes de trabajo se planifican; las órdenes en otro estado quedan como están. |
| Una orden no detiene a las demás | Una orden que no se puede confirmar queda en borrador, no se guarda nada de lo que empezó a escribir y su chatter dice por qué. |
| Resultado a la vista | Una notificación dice cuántas órdenes se confirmaron, cuántas fallaron y cuáles, y cuántas no estaban en borrador. |
| Rastro | Cada orden confirmada dice *Orden confirmada y planificada masivamente.* en su chatter. |

### Para quién es

* **Planificadores de producción** que liberan de una vez las órdenes del día siguiente.
* **Supervisores** que confirman órdenes que preparó otra persona.

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 18.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Aplicaciones de Odoo | Fabricación |
| Módulos propios que necesita | Ninguno |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

<ol class="steps">
<li>Copie la carpeta del módulo y las carpetas de los módulos que necesita en su ruta de addons personalizados (o agréguelas a su repositorio de Odoo.sh).</li>
<li>Reinicie el servidor de Odoo.</li>
<li>Vaya a <span class="menu">Aplicaciones</span>, haga clic en <span class="menu">Actualizar lista de aplicaciones</span>, busque <strong>MRP Production Bulk Confirm</strong> y haga clic en <span class="menu">Activar</span>. Odoo instala con él las aplicaciones y los módulos que necesita.</li>
</ol>

El módulo no tiene ajustes. El botón y la acción se muestran a los usuarios de Fabricación (*Fabricación / Usuario* y superiores).

## Uso diario

<ol class="steps">
<li>Vaya a <span class="menu">Fabricación › Operaciones › Órdenes de fabricación</span> y filtre los borradores que quiere liberar (por ejemplo, por fecha programada).</li>
<li>Marque las órdenes. Aparece el botón con un check <strong>Confirmar y planificar</strong> encima de la lista.</li>
<li>Haga clic. Odoo confirma cada borrador y planifica sus órdenes de trabajo, y luego muestra el resultado.</li>
</ol>

![Cuatro órdenes en borrador del 16 de diciembre seleccionadas: el botón Confirmar y planificar encima de la lista](images/es/01_selection.png)

La misma acción está en el menú *Acciones*, como **Validación masiva de órdenes de fabricación**:

![Acciones › Validación masiva de órdenes de fabricación](images/es/02_action_menu.png)

## Ejemplo práctico: las órdenes del 16 de diciembre

La empresa de demostración, **Lácteos Valle Verde S.A.**, prepara cuatro borradores para el 16 de diciembre:

| Origen | Producto | Cantidad | Nota |
|---|---|---|---|
| MFG-BULK-1 | Queso cheddar en bloque | 200 kg | Rendimiento 0,95 |
| MFG-BULK-2 | Cuña de cheddar 250 g | 120 Unidades | |
| MFG-BULK-3 | Caja navideña de quesos | 15 Unidades | |
| MFG-BULK-4 | Horma de queso Gouda | 30 Unidades | Masa unitaria aún sin registrar |

El Gouda se fabrica en modo *Presentación* (*MRP Consumption Factor*), que necesita la masa real de la horma antes de confirmar la orden. Nadie ha pesado la cuajada todavía, así que esa orden no se puede confirmar.

El planificador selecciona las cuatro órdenes y hace clic en **Confirmar y planificar**. La notificación dice que se confirmaron tres órdenes y que una falló, y la nombra:

![Tres órdenes confirmadas, MFG-BULK-4 rechazada](images/es/03_notification.png)

La orden del Gouda sigue en borrador. Su chatter guarda el motivo, así que quien la abra sabe qué corregir:

![La orden rechazada: el motivo en su chatter](images/es/04_failed_chatter.png)

Las órdenes confirmadas tienen sus órdenes de trabajo planificadas y una nota en el chatter:

![Una orden confirmada: Orden confirmada y planificada masivamente.](images/es/05_confirmed_chatter.png)

Cuando se pesen las hormas, el planificador escribe la masa unitaria en MFG-BULK-4 y la confirma, sola o con la siguiente selección.

## Cómo funciona

Para cada orden seleccionada, en el orden de la selección:

1. Una orden que no está en borrador se cuenta como *no estaba en borrador* y no se toca.
2. Un borrador se confirma y sus órdenes de trabajo se planifican, dentro de un punto de guardado propio.
3. Si algo falla (un campo que falta, una regla de otro módulo, un error de planificación), se deshace todo lo que esa orden escribió, la orden queda en borrador y el mensaje de error se publica en su chatter.
4. Se procesa la orden siguiente.

Al final la notificación da los tres conteos y las referencias de las órdenes que fallaron.

## Límites

* Las órdenes se confirman con los permisos del usuario que hace clic. Un usuario que no puede confirmar una orden a mano tampoco puede confirmarla de forma masiva.
* La planificación sigue las reglas de Odoo: centros de trabajo, horario laboral y el orden de la selección.
* Una selección muy grande se procesa en una sola petición. Para cientos de órdenes, libérelas por partes.

## Preguntas frecuentes

**¿Confirma órdenes que ya están confirmadas?**
No. Solo borradores. Las demás se cuentan en la notificación y quedan como están.

**¿Qué pasa con una orden que falla?**
Queda en borrador, no se guarda nada de lo que empezó a escribir y su chatter dice por qué. Corrija la causa y vuelva a confirmarla.

**¿Puedo usarlo desde el formulario de una orden?**
Sí, desde *Acciones › Validación masiva de órdenes de fabricación*; es lo mismo que hacer clic en *Confirmar* y *Planificar*.

## La familia de Fabricación

Este módulo es una pieza de una familia para plantas que trabajan con Fabricación de Odoo; cada pieza funciona sola o junto con las demás. *Manufacturing Suite* (gratuito) las instala de una vez.

| Módulo | Qué hace |
|---|---|
| MRP Production Costs | Costo planificado y real de cada orden de fabricación: materiales, mano de obra con el costo del empleado, costos indirectos y el costo adicional de la subcontratación, con informes PDF. |
| MRP Production Byproduct Costs | Los subproductos en el costo de la orden y el costo unitario neto de su valor. |
| MRP Consumption Factor | Componentes consumidos según el rendimiento real de la orden o la masa real de un producto de peso variable. |
| MRP Kit Component COGS | El costo de ventas de los kits que no se almacenan, una línea por componente, en las facturas de cliente. |
| MRP Unbuild from Picking | Desmantelar los productos fabricados de un traslado interno desde el propio traslado. |
| MRP Auto Generate Lot | El lote del producto terminado escrito al confirmar, por fecha o por día juliano y turno. |
| MRP Production Bulk Confirm | Confirmar y planificar una selección de órdenes en un clic; un error no detiene al resto. |
| MRP Moves History Fields | Enlace gratuito: consumo, producto terminado, subproducto y desmantelamiento separados en el historial de movimientos. |

Los controles de fabricación de la auditoría de cierre (*MRP Audit Checks*: órdenes detenidas, productos terminados sin valor, componentes a costo cero) pertenecen a la familia de auditoría y se venden aparte.

## Soporte

Consultas, instalación, personalizaciones y traducciones: escriba a **{{support}}**, {{author}}. Indíquenos su versión de Odoo y, si se trata de un problema, envíe una captura de pantalla.
