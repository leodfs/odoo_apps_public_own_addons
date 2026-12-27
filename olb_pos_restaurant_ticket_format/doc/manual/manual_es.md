---
title: Datos del restaurante en el ticket de factura
subtitle: Los comensales, el piso y la mesa de una orden del restaurante, impresos en su ticket de factura.
edition: Community y Enterprise
---

## Introducción

El recibo del punto de venta de un restaurante dice dónde se atendió la orden y para cuántas personas. La factura de esa misma orden, impresa con el formato ticket (*Invoice Ticket Format*), no lo dice: lleva el cliente, el cajero y el número de orden, pero no la mesa.

Este módulo gratuito añade esos datos al ticket de factura de una orden del punto de venta. Después del número de orden imprime:

- **Número de comensales**: los comensales de la orden;
- **Piso**: el piso de su mesa;
- **Mesa**: el número de su mesa.

Cada línea aparece solo cuando la orden tiene ese dato: una venta directa (sin mesa) muestra solo sus comensales. Las facturas que no vienen del punto de venta no cambian.

### Qué incluye

| Línea | Cuándo aparece |
|---|---|
| Número de comensales | La orden tiene comensales. |
| Piso | La orden se tomó en una mesa de un piso. |
| Mesa | La orden se tomó en una mesa. |

No añade ajustes, menús, modelos ni permisos: los datos vienen de la orden del punto de venta.

### Para quién es

Restaurantes que entregan facturas en la caja (empresas que quieren la mesa de un almuerzo de trabajo en la factura, restaurantes donde la factura reemplaza al recibo) y las imprimen en el ticket de 80 mm.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Aplicaciones necesarias | Punto de venta con el restaurante (`pos_restaurant`), Facturación |
| Módulos necesarios | *POS Ticket Format* (y sus propias dependencias, entre ellas *Invoice Ticket Format*), del mismo autor |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

### Instalación

<ol class="steps">
<li>Copia la carpeta del módulo y las de sus módulos necesarios en tu ruta de addons personalizados (o añádelas a tu repositorio de Odoo.sh) y reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span> y pulsa <span class="menu">Actualizar lista de aplicaciones</span>. Odoo Apps no lo descarga con <em>POS Ticket Format</em>: descárgalo junto con él (es gratuito). Ya entre tus módulos, se instala solo cuando el restaurante y <em>POS Ticket Format</em> están instalados; si no, busca <strong>POS Restaurant Ticket Format</strong> y pulsa <span class="menu">Activar</span>.</li>
</ol>

## Uso, paso a paso

<ol class="steps">
<li>En la caja, abre la mesa (la mesa 12 de la <em>Terraza</em> en la demostración), indica los comensales (tres) y el cliente, añade la orden y envíala a cocina como siempre.</li>
<li>En el pago, elige el método de pago y marca <strong>Factura</strong>; luego valida. Odoo crea la factura de la orden.</li>
<li>En el backend, abre la factura (<span class="menu">Punto de venta › Órdenes › Órdenes</span>, la orden, botón inteligente <strong>Factura</strong>; o <span class="menu">Facturación › Clientes › Facturas</span>) e imprímela con el menú del engranaje <span class="menu">⚙ › Imprimir › Facturas ticket</span>.</li>
</ol>

![El menú de impresión de la factura: el ticket de factura](images/es/01_print_menu.png)

El ticket imprime, después del número de orden, los comensales, el piso y la mesa:

![El ticket de factura de la mesa 12: Número de comensales 3, Piso Terraza, Mesa 12](images/es/02_ticket_rows.png)

El mismo ticket, tal como lo imprime el PDF:

![El PDF del ticket de factura de la mesa 12](images/es/03_ticket_pdf.png)

Una venta directa no tiene mesa: su ticket muestra solo los comensales.

![El ticket de factura de una venta directa: solo Número de comensales 2](images/es/04_direct_rows.png)

## Ejemplo resuelto

El restaurante de la demostración, *La Ribera*, tiene los pisos *Salón* y *Terraza*.

**Caso 1, una mesa.** Lucía abre la mesa 12 de la *Terraza* para *Consultora Norte S.A.C.*, tres comensales: una ensalada César, un salmón a la parrilla, un risotto de hongos y un agua con gas. La cobra en efectivo con **Factura**. El ticket de factura dice *Número de comensales: 3*, *Piso: Terraza*, *Mesa: 12* después del número de orden.

**Caso 2, una venta directa.** Un cliente de *Consultora Norte S.A.C.* compra una hamburguesa clásica y una limonada en el mostrador, dos comensales, con **Factura**. El ticket dice *Número de comensales: 2*, sin piso ni mesa.

## Preguntas frecuentes

**¿Hay que configurar algo?**
No. Una vez instalado, cada ticket de factura de una orden del restaurante muestra los datos.

**El ticket de una orden no muestra la mesa.**
La orden no se tomó en una mesa (venta directa o para llevar), o se sacó de su mesa antes del pago.

**¿Cambia la factura A4 o el recibo del punto de venta?**
No. Solo el ticket de factura (*Invoice Ticket Format*) de las órdenes del punto de venta.

**¿Funciona con facturas creadas después desde la orden?**
Sí. Los datos vienen de la orden a la que pertenece la factura, cada vez que se imprime.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
