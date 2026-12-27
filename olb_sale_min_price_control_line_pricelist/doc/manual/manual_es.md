---
title: Control de precio mínimo en ventas - Lista por línea
subtitle: Una línea de venta con su propia lista de precios toma el precio mínimo de esa lista, no el de la lista de la orden.
edition: Community y Enterprise
---

## Introducción

*Control de precio mínimo en ventas* compara cada línea de la orden de venta con el precio mínimo del nivel de margen de su lista de precios. *Lista de precios por línea de pedido* permite que una línea se valorice con su propia lista. Este enlace gratuito los une: el mínimo de una línea sale de la lista con que realmente se valoriza.

### Qué incluye

| Función | Qué hace |
|---|---|
| Mínimo de la línea | Del nivel de margen de la lista de la línea (o del nivel del precio de venta, si esa lista no tiene nivel), no de la lista de la orden. |
| Al instante | Elegir o quitar la lista de una línea actualiza su mínimo, el aviso de su precio neto y el control de la orden. |
| Órdenes confirmadas protegidas | En modo restrictivo, cambiar la lista de una línea de una orden confirmada se controla como un cambio de su precio, también si viene de una importación o de la API. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Ventas |
| Módulos propios que necesita | Control de precio mínimo en ventas y Lista de precios por línea de pedido |
| Se instala solo con | Los dos módulos |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a los dos módulos que enlaza, y reinicia el servidor de Odoo.</li>
<li>Si los dos módulos ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Sale Minimum Price Control - Line Pricelist</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

No hay nada que configurar: los modos y ajustes son los de *Control de precio mínimo en ventas*.

## Cómo funciona

La cotización está en el precio público, pero el filtro de aceite se valoriza con su propia lista **Distribuidor**, con un 8 % de descuento. Su mínimo (45,11) es el precio del nivel de margen de distribuidor, así que el precio neto de 41,50 queda debajo, en rojo:

![Una línea con lista propia, debajo del mínimo de esa lista](images/es/01_line_pricelist.png)

Al quitar la lista de la línea, se valoriza otra vez con la lista de la orden: el mínimo pasa a ser el del nivel del precio de venta (38,88) y la línea ya no queda debajo:

![La misma línea de vuelta en la lista de la orden](images/es/02_order_pricelist.png)

| Línea | Mínimo |
|---|---|
| Lista propia con nivel de margen | El mínimo de ese nivel. |
| Lista propia sin nivel de margen | El mínimo del nivel del precio de venta. |
| Sin lista propia | Como en *Control de precio mínimo en ventas*: el nivel de la lista de la orden. |
| Productos de un combo | No se controlan, como en *Control de precio mínimo en ventas*. |

Las aprobaciones funcionan igual: una lista que baja el precio neto de una línea aprobada, o sube su mínimo, deshace la aprobación.

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando los dos módulos están instalados.

**¿Quién puede elegir la lista de una línea?**
Los usuarios con el permiso de *Lista de precios por línea de pedido*. Este enlace no lo cambia.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
