---
title: POS Translation Fix
subtitle: Los textos del punto de venta que Odoo deja en inglés, en el idioma del cajero.
edition: Community y Enterprise
---

## Introducción

Algunos textos del punto de venta de Odoo 19.0 se quedan en inglés, sea cual sea el idioma del cajero. Odoo los escribe dentro del código, donde sus traducciones nunca llegan, o los deja fuera de sus archivos de traducción. En una tienda que trabaja en español, los cajeros ven *No orders found*, *: Add* u *out* en medio de pantallas que están en español, y esas mismas palabras en inglés terminan en el registro de la sesión y en las etiquetas del extracto de efectivo.

Este módulo hace que esos textos se puedan traducir y trae su traducción al español. No cambia el funcionamiento del punto de venta: los mismos botones, los mismos montos, los mismos registros. Una vez entre sus módulos, se instala solo junto con el punto de venta.

### Qué incluye

| Dónde | Odoo muestra | Con el módulo |
|---|---|---|
| Lista de órdenes, cuando está vacía | Loading..., No orders found | Cargando..., No se encontraron órdenes |
| Título de la ventana de nota de una línea | Linterna de camping: Add Nota | Linterna de camping: Agregar Nota |
| Icono de lote o número de serie de una línea (texto al pasar el mouse) | Valid product lot, Invalid product lot | Lote de producto válido, Lote de producto no válido |
| Campo de correo de la pantalla del ticket | e.g. john.doe@mail.com | p. ej., juan.perez@correo.com |
| Entrada y salida de efectivo: aviso | Se realizo un pago en efectivo out de $ 15,00 con éxito. | Se registró correctamente una salida de efectivo de $ 15,00. |
| Entrada y salida de efectivo: ticket impreso | EFECTIVO OUT | SALIDA DE EFECTIVO |
| Entrada y salida de efectivo: registro de la sesión | Efectivo out - Importe: $ 15,00 | Salida de efectivo - Importe: $ 15,00 |
| Entrada y salida de efectivo: etiqueta de la línea del extracto de efectivo | Tienda Centro/00001-out-Movilidad | Tienda Centro/00001-Salida de efectivo-Movilidad |

Una entrada de efectivo queda aún peor sin el módulo: Odoo traduce la palabra suelta *in* como la preposición *en*.

### Para quién es

Todo punto de venta que trabaje en español (es, es_419, es_PE), o en otro idioma una vez agregada su traducción.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de Venta |
| Idiomas | Español (es, es_419, es_PE). Otros idiomas a pedido. |
| Precio | Gratis |

### Instalación

<ol class="steps">
<li>Copie la carpeta del módulo en su ruta de addons personalizados (o agréguela a su repositorio de Odoo.sh).</li>
<li>Reinicie el servidor de Odoo.</li>
<li>Vaya a <span class="menu">Aplicaciones</span>, haga clic en <span class="menu">Actualizar lista de aplicaciones</span>, busque <strong>POS Translation Fix</strong> y haga clic en <span class="menu">Activar</span>. Una vez en su ruta de addons, se instala solo junto con el Punto de Venta. Sus partes gratuitas, <em>POS Restaurant Translation Fix</em> (restaurante) y <em>POS Preparation Display Translation Fix</em> (pantalla de preparación), tampoco vienen con el punto de venta: descárguelas también si usa esas aplicaciones; se instalan solas en cuanto están en su ruta de addons.</li>
<li>Verifique que el español esté activo (<span class="menu">Ajustes › Idiomas</span>): las traducciones del módulo se cargan en cada idioma activo que cubren.</li>
<li>Recargue el punto de venta en el navegador de cada caja, para que cargue los textos nuevos.</li>
</ol>

### Qué crea la instalación

Nada en la base de datos: ningún menú, ajuste, modelo, permiso, acción planificada ni reporte. El módulo solo agrega los textos traducidos y los cambios de pantalla que permiten traducirlos. Al desinstalarlo vuelven los textos estándar.

## Cómo funciona

El punto de venta muestra sus textos en el idioma del usuario de Odoo que lo abre. Odoo traduce un texto solo si está escrito como texto traducible y figura en los archivos de traducción. Los textos de la tabla anterior fallan en una de las dos condiciones: algunos están escritos como código (la lista vacía de órdenes, el texto del icono de lote, el ejemplo de correo), otros se arman con pedazos (el título de la nota, el tipo de movimiento de efectivo) y otros faltan en los archivos de traducción. El módulo reescribe cada uno como un solo texto traducible y agrega su traducción. Las traducciones de Odoo para el resto del punto de venta no se tocan.

No hay nada que configurar: si el idioma del usuario es español, el cajero ve los textos en español.

## Qué ve el cajero

Las capturas vienen de un punto de venta de demostración en español, *Tienda Centro*, con el cajero Martín Salazar.

### 1. La lista de órdenes

<ol class="steps">
<li>Haga clic en <strong>Órdenes</strong> arriba en la caja.</li>
<li>Busque algo que no coincida con ninguna orden.</li>
</ol>

La lista vacía dice **No se encontraron órdenes**; mientras las órdenes se cargan desde el servidor dice **Cargando...**.

![La lista de órdenes cuando nada coincide: No se encontraron órdenes](images/es/02_no_orders.png)

### 2. La nota de una línea

<ol class="steps">
<li>Agregue un producto a la orden (aquí una <em>Linterna de camping</em>).</li>
<li>Haga clic en <strong>Nota</strong>.</li>
</ol>

El título de la ventana nombra el producto y el botón: **Linterna de camping: Agregar Nota**. Odoo lo arma con el nombre del producto y un *: Add* en inglés. Cuando no hay una línea seleccionada, el título es **Agregar** seguido del nombre del botón.

![La ventana de nota de una línea: Linterna de camping: Agregar Nota](images/es/05_line_note.png)

### 3. El lote o número de serie de una línea

Para un producto con seguimiento por lote o número de serie, la línea de la orden muestra un icono de lista, verde cuando el lote es válido y rojo cuando falta o es incorrecto. Su texto (al pasar el mouse) dice **Lote de producto válido** o **Lote de producto no válido**.

### 4. El ticket enviado por correo

Después del pago, la pantalla del ticket tiene un campo para enviarlo por correo. Su dirección de ejemplo es **p. ej., juan.perez@correo.com**.

![La pantalla del ticket: el campo de correo con su ejemplo traducido](images/es/04_receipt_email.png)

### 5. Entrada y salida de efectivo

<ol class="steps">
<li>Abra el menú <strong>☰</strong> de la caja y haga clic en <strong>Entrada/salida de efectivo</strong>.</li>
<li>Elija <strong>Entrada de efectivo</strong> o <strong>Salida de efectivo</strong>, escriba el monto y el motivo, y haga clic en <strong>Confirmar</strong>.</li>
</ol>

![Una salida de efectivo de $ 15 con el motivo Movilidad](images/es/03_cash_out.png)

El tipo de movimiento ahora es un solo texto traducido en todos los lugares donde aparece:

| Dónde | Qué dice |
|---|---|
| Aviso en caja | Se registró correctamente una salida de efectivo de $ 15,00. |
| Ticket impreso del movimiento (con impresora de tickets) | SALIDA DE EFECTIVO, luego el monto y el motivo. Se quita el *EFECTIVO* que Odoo pone antes del tipo, porque el tipo ya lo dice. |
| Registro de la sesión (historial de la sesión en <span class="menu">Punto de venta › Órdenes › Sesiones</span>) | Caja registradora abierta (Salida de efectivo - Importe: $ 15,00) |
| Etiqueta de la línea del extracto de efectivo (en *Detalles* de los movimientos de efectivo y en Contabilidad) | Tienda Centro/00001-Salida de efectivo-Movilidad |

![El aviso después de la salida de efectivo](images/es/07_cash_out_done.png)

![El registro de la sesión, con la salida de efectivo en español](images/es/10_session_log.png)

Un movimiento de cero no se registra, y la caja lo avisa en español: **Se ignora la entrada/salida de efectivo de $ 0,00.**

![Un movimiento de efectivo de cero se ignora](images/es/09_cash_ignored.png)

Una entrada de efectivo funciona igual, con **Entrada de efectivo**.

## Referencia

| Elemento | Valor |
|---|---|
| Permisos | Ninguno. Todos los usuarios del punto de venta ven los textos traducidos. Quién puede hacer un movimiento de efectivo lo decide Odoo, como antes. |
| Ajustes | Ninguno. |
| Acciones planificadas, reportes, asistentes | Ninguno. |
| Errores | Ninguno. El módulo no agrega validaciones; sus únicos mensajes son los dos avisos de efectivo de arriba. |
| Archivos de traducción | Español de España, Latinoamérica y Perú (12 textos cada uno). |
| Sin conexión | Los textos son parte de los archivos del punto de venta, así que también se traducen sin conexión. La línea del extracto y el registro de la sesión se escriben cuando la caja llega al servidor, igual que sin el módulo. |

La ventana de movimiento de efectivo mantiene todos los pasos estándar (línea del extracto, registro de la sesión, ticket, aviso); solo cambian los textos.

## Preguntas frecuentes

**¿Cambia el funcionamiento del punto de venta?**
No. Solo hace que los textos se puedan traducir; botones, montos, tickets y registros funcionan como antes.

**Lo instalé y sigo viendo inglés.**
Recargue el punto de venta en el navegador (la caja guarda sus archivos en caché), verifique que el español esté activo y que el usuario de Odoo que abre el punto de venta tenga el español como idioma. Si activó el español después del módulo, actualice sus traducciones en <span class="menu">Ajustes › Idiomas</span>.

**Los movimientos de efectivo antiguos siguen diciendo "out".**
Las etiquetas ya escritas no cambian; los movimientos hechos después de instalar el módulo llevan el tipo traducido.

**¿Pueden agregar mi idioma?**
Sí. Ahora los textos se traducen como cualquier otro: podemos agregar la traducción de su idioma a pedido.

**¿Funciona con Odoo Community?**
Sí. Solo necesita la aplicación Punto de Venta.

## Soporte

Para consultas o ayuda con el módulo, escriba a **{{support}}**. Incluya su versión y edición de Odoo, y una captura de pantalla si puede.
