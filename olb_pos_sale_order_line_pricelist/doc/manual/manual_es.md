---
title: Lista de precios por línea de las cotizaciones en el punto de venta
subtitle: Una cotización cobrada en la caja conserva la lista de precios de cada línea, y el análisis de ventas agrupa también la caja por lista de la línea.
edition: Community y Enterprise
---

## Introducción

Con **Sale Order Line Pricelist**, cada línea de una cotización puede tener su propia lista de precios. Con **POS Order Line Pricelist**, lo mismo en la caja. Muchas tiendas preparan la cotización en Ventas y la cobran en el mostrador (*Cotización/orden › Cerrar la orden*).

Sin este puente, la orden del punto de venta que cobra la cotización perdería la lista de cada línea, y el análisis de ventas solo agruparía por lista de la línea las cotizaciones, no la caja. Este puente gratuito, que se instala solo con los dos módulos y el enlace entre Ventas y el punto de venta cuando está entre tus módulos:

* hace que **cada línea cobrada en la caja conserve la lista de precios** con la que se valorizó en la cotización;
* agrega la caja al análisis **Lista de precios de la línea** de <span class="menu">Ventas › Reportes</span>, junto a las cotizaciones y órdenes de venta.

### Qué incluye

| Función | Qué hace |
|---|---|
| La cotización conserva sus listas | Al cerrar en la caja una cotización, cada línea de la orden del punto de venta toma la lista de su línea de venta. |
| Un solo análisis | **Lista de precios de la línea** en el análisis de ventas también da la lista de cada línea vendida en la caja (la suya o la de su orden). |
| Nada que configurar | Se instala solo con Sale Order Line Pricelist, POS Order Line Pricelist y Punto de venta - Ventas cuando está entre tus módulos: descárgalo también. No tiene campos, menús ni ajustes propios. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta, Ventas |
| Módulos requeridos | Sale Order Line Pricelist, POS Order Line Pricelist, Punto de venta - Ventas (*pos_sale*) |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con los módulos requeridos: descárgalo junto con ellos. Ya entre tus módulos, se instala solo en cuanto están instalados. Si ya lo estaban antes de que llegara, instálalo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Sale Order Line Pricelist</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

No tiene ajustes propios. La lista por línea se activa en Ventas (Sale Order Line Pricelist) y en el punto de venta (**Lista de precios por línea**, POS Order Line Pricelist).

## Uso paso a paso

### 1. La cotización con listas por línea

En la demo de Cumbre Outdoor, Distribuidora Andina pide una bolsa de dormir a precio de *Distribuidor*, 12 pares de medias a precio *Mayorista* y una polera con el descuento de *Club Sendero*. La cotización tiene la lista *Precio público*, y cada línea su propia lista:

![La orden de venta: cada línea con su lista de precios](images/es/01_sale_order.png)

### 2. Cobrar en la caja

<ol class="steps">
<li>En la caja, abre <span class="menu">⋮ › Cotización/orden</span>.</li>
<li>Elige la orden de Distribuidora Andina.</li>
<li>Toca <span class="menu">Cerrar la orden</span>, cobra y valida.</li>
</ol>

La orden del punto de venta conserva la lista de cada línea: *Distribuidor* para la bolsa (104,00), *Mayorista* para las medias (146,88) y *Club Sendero* para la polera (60,54), 311,42 en total:

![La orden del punto de venta: las listas de la cotización en cada línea](images/es/02_pos_order.png)

### 3. El análisis de ventas

En <span class="menu">Ventas › Reportes › Ventas</span>, en la vista de tabla dinámica, agrupa las filas por **Lista de precios de la línea** y las columnas por **Equipo de ventas**. Las ventas de la caja (equipo *Punto de venta*) aparecen junto a las de Ventas, repartidas por la lista realmente aplicada a cada línea:

![El análisis de ventas por lista de la línea: Ventas y el punto de venta](images/es/03_sales_analysis.png)

Una línea de la caja sin lista propia aparece con la lista de su orden.

## Preguntas frecuentes

**¿Y si cambio la lista de una línea en la caja antes de cobrar?**
La línea toma la lista elegida en la caja; el puente solo completa las líneas que llegan sin lista.

**¿Funciona con anticipos?**
El puente actúa sobre las líneas de la cotización que se cobran en la caja; un anticipo es una línea propia del punto de venta.

**¿Funciona con Odoo Community?**
Sí. Necesita las aplicaciones Punto de venta y Ventas.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, envía una captura de pantalla. Personalizaciones a pedido.
