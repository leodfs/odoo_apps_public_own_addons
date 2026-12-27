---
title: Precio mínimo con lista de precios por línea
subtitle: En la caja, el precio mínimo de una línea con lista de precios propia sale del nivel de margen de esa lista, no del de la lista de la orden.
edition: Community y Enterprise
---

## Introducción

Con **POS Minimum Price Control**, la caja compara cada línea con el precio mínimo de los márgenes: el del nivel de margen de la lista de precios de la orden. Con **POS Order Line Pricelist**, el cajero puede dar a una línea su propia lista de precios, por ejemplo *Distribuidor* para una mochila dentro de una orden a *Precio público*.

Sin este puente, esa línea se compararía con el mínimo de la lista de la orden: un mínimo que no corresponde al precio con el que se vende. Este puente gratuito, que se instala solo con los dos módulos cuando está entre los tuyos, hace que **la línea tome el mínimo del nivel de margen de su propia lista** (o del nivel del precio de venta cuando la lista no tiene nivel), en la caja y en el servidor, de la misma forma.

### Qué incluye

| Función | Qué hace |
|---|---|
| El mínimo de la lista de la línea | Una línea con lista propia (y los productos de un combo valorizado así) se compara con el mínimo del nivel de margen de esa lista. |
| Sin nivel en la lista | Si la lista de la línea no tiene nivel de margen, vale el nivel del precio de venta, como para cualquier lista. |
| En la caja | La línea en rojo, el aviso y el diálogo al pagar usan ese mínimo, también sin conexión. |
| En el servidor | El servidor controla con el mismo mínimo cuando llega la orden. |
| Nada que configurar | Se instala solo con POS Minimum Price Control y POS Order Line Pricelist cuando está entre tus módulos: descárgalo también. No tiene campos, menús ni ajustes propios. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta |
| Módulos requeridos | POS Minimum Price Control, POS Order Line Pricelist |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con los dos módulos: descárgalo junto con ellos. Ya entre tus módulos, se instala solo en cuanto están instalados los dos. Si ya lo estaban antes de que llegara, instálalo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Minimum Price Control - Line Pricelist</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

No tiene ajustes propios. Sigue los de los dos módulos:

| Ajuste | Dónde | Qué decide |
|---|---|---|
| Niveles de margen | <span class="menu">Ajustes › Precios por margen › Niveles de margen</span> | El margen mínimo de cada lista de precios y del precio de venta. |
| Precios debajo del mínimo | Ajustes del punto de venta, Precios (POS Minimum Price Control) | El modo del control: como la compañía, desactivado, informativo o restrictivo. |
| Lista de precios por línea | La misma sección (POS Order Line Pricelist) | El cajero elige la lista de una línea. |

En la demo de Cumbre Outdoor, el nivel **Precio de tienda** (precio de venta) tiene un margen mínimo de 25 % y el nivel **Distribuidor** (lista Distribuidor) uno de 15 %.

## En la caja

La mochila Trail 30L cuesta 55,00. A *Precio público* (88,00) su mínimo es el del precio de tienda: 68,75. A precio de *Distribuidor* (71,50), su mínimo es el del nivel Distribuidor: 63,25.

En la demo, la cajera da a la mochila la lista **Distribuidor** y luego un 15 % de descuento: 60,78. La línea se compara con el mínimo de 63,25 de su lista, se marca en rojo y la cajera recibe el aviso:

![La mochila con la lista Distribuidor y 15 % de descuento: debajo del mínimo de 63,25](images/es/01_line_minimum.png)

Al pagar, el diálogo de las líneas debajo del mínimo muestra ese mismo mínimo, y en modo restrictivo el pago no se valida hasta corregir la línea (salvo que la cajera esté autorizada).

Una línea que sigue a la lista de la orden se compara, como siempre, con el mínimo de la lista de la orden.

## En el servidor

Cuando llega la orden, el servidor calcula el mínimo de cada línea con su propia lista, igual que la caja. Una orden cobrada sin conexión debajo de ese mínimo se conserva y se marca, como en POS Minimum Price Control.

## Preguntas frecuentes

**¿Qué pasa si la lista de la línea no tiene nivel de margen?**
La línea toma el mínimo del nivel del precio de venta, como cualquier lista sin nivel.

**¿Y los combos?**
Los productos de un combo valorizado con una lista propia toman el mínimo de esa lista.

**¿Funciona sin conexión?**
Sí, con los mínimos ya cargados en la caja. El servidor vuelve a controlar cuando llega la orden.

**¿Funciona con Odoo Community?**
Sí. Necesita la aplicación Punto de venta.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, envía una captura de pantalla. Personalizaciones a pedido.
