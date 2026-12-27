---
title: POS Combo Advanced - Invoice Ticket Format
subtitle: El ticket de factura de un combo vendido a su propio precio, sin una línea por cada opción que incluye.
edition: Community y Enterprise
---

## Introducción

Con *POS Combo Advanced*, un combo se vende al precio de su producto y sus opciones van incluidas a 0: la factura cobra la línea del combo con su precio, seguida de una línea a 0 por cada opción incluida. En una factura A4 no molesta. En el ticket de 80 mm de *Invoice Ticket Format*, impreso en el mostrador, cada bebida, acompañamiento o sabor incluido suma una línea que el cliente no paga.

Este módulo gratuito agrega un ajuste por punto de venta. Cuando está activado, el ticket de factura de los pedidos de ese punto de venta muestra el combo y sus opciones cobradas, y deja fuera las opciones incluidas a 0. Solo cambia el ticket impreso: la factura, sus asientos contables y los movimientos de stock conservan todas las líneas.

### Qué incluye

| Función | Qué hace |
|---|---|
| Ocultar componentes del combo en la factura | Un ajuste en la sección *Facturas y recibos* de cada punto de venta. |
| Ticket más corto | El ticket de factura deja fuera las opciones de un combo facturadas a 0. |
| Se mantienen las opciones cobradas | Una opción que suma su precio extra se cobra, así que se queda en el ticket. |
| Solo en papel | La factura, el formato A4, los asientos contables y el stock no cambian. |

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Módulos necesarios | *POS Combo Advanced* e *Invoice Ticket Format* |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

### Instalación

Es gratuito, pero Odoo Apps no lo descarga con *POS Combo Advanced* ni con *Invoice Ticket Format*: descárgalo junto con ellos. Ya entre tus módulos, se instala solo cuando los dos están instalados. Si ya lo estaban antes de que llegara, instálalo a mano: <span class="menu">Aplicaciones</span>, <span class="menu">Actualizar lista de aplicaciones</span>, busca **POS Combo Advanced - Invoice Ticket Format** y pulsa <span class="menu">Activar</span>.

El ajuste empieza desmarcado en todos los puntos de venta: el ticket no cambia hasta que lo marques. Una base de datos que ya tenía los dos módulos recibe este con la actualización de *POS Combo Advanced* a 19.0.1.0.1.

## Configuración

Ve a <span class="menu">Punto de venta › Configuración › Ajustes</span>, elige el punto de venta y, en la sección **Facturas y recibos**, marca **Ocultar componentes del combo en la factura**:

![Ocultar componentes del combo en la factura, en la sección Facturas y recibos](images/es/01_setting.png)

Guarda. El ajuste se lee al imprimir el ticket: se aplica a las facturas de ese punto de venta que se impriman desde ese momento, también a las antiguas.

## El ticket, antes y después

Abre la factura del pedido e imprímela con <span class="menu">⚙ › Imprimir › Facturas ticket</span>. El pedido de la demostración tiene dos Combos hamburguesa, un Almuerzo italiano y una Caja de pastelería.

Sin el ajuste, todas las opciones están en el ticket, las incluidas a 0:

![El ticket de factura con todas las opciones](images/es/02_ticket_all.png)

Con el ajuste, el ticket muestra cada combo con su precio y solo las opciones que se cobran (las cobradas y las piezas extra):

![La misma factura: los combos y sus opciones cobradas](images/es/03_ticket_hidden.png)

Los totales, los impuestos y el resto del ticket son los mismos.

## Conviene saber

- Una línea se deja fuera cuando está a 0 y su producto es una opción de un combo de ese pedido. Si el mismo producto también se vende suelto en ese pedido con un descuento del 100 %, esa línea también está a 0 y también se deja fuera.
- Solo cambia el ticket de *Invoice Ticket Format*. La factura A4 y el PDF que se envía por correo siguen listando todas las opciones.
- Una factura que agrupa pedidos de varios puntos de venta oculta las opciones si uno de esos puntos de venta tiene el ajuste activado.

## Preguntas frecuentes

**El ticket sigue mostrando las opciones incluidas.**
Comprueba el ajuste en el punto de venta del pedido y vuelve a imprimir el ticket.

**¿Se oculta una opción que cuesta extra?**
No. Solo se dejan fuera las líneas a 0; una opción cobrada se factura y se queda.

**¿Cambia la factura o la contabilidad?**
No. La factura conserva todas las líneas, con los mismos asientos y movimientos de stock; solo el ticket impreso es más corto.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura.
