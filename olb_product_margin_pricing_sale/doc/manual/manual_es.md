---
title: Precios por margen - Ventas
subtitle: Los niveles de margen y los márgenes de cada producto en los menús de Ventas, para quienes fijan los precios.
edition: Community y Enterprise
---

## Introducción

*Precios por margen* calcula el precio de venta y los precios de lista de cada producto a partir de su costo final de compra y un margen por nivel. Sus pantallas se abren desde los botones de sus ajustes. Este enlace gratuito las pone donde trabaja el equipo de ventas: en los menús de la aplicación Ventas.

### Qué incluye

| Función | Qué hace |
|---|---|
| Menú Niveles de margen | <span class="menu">Ventas › Configuración › Niveles de margen</span>: los niveles, sus márgenes por defecto y mínimos y los márgenes por categoría. |
| Menú Márgenes de productos | <span class="menu">Ventas › Productos › Márgenes de productos</span>: todos los márgenes de todos los productos, editables en la lista. |
| Mismos permisos | Los menús siguen los permisos de *Precios por margen*: nadie recibe un permiso que no tenía. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Ventas |
| Módulos propios que necesita | Precios por margen (y el Historial de costos de compra, que este necesita) |
| Se instala solo con | Ventas y Precios por margen |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Es un módulo de enlace: no tiene nada que configurar. Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados Ventas y Precios por margen.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a Precios por margen, y reinicia el servidor de Odoo.</li>
<li>Si Ventas y Precios por margen ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Product Margin Pricing - Sales</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

## Los menús

**Niveles de margen** está en <span class="menu">Ventas › Configuración</span>, en la sección *Productos*:

![Niveles de margen en la configuración de Ventas](images/es/01_config_menu.png)

Abre los mismos niveles que el botón **Niveles de margen** de los ajustes: el nivel del precio de venta y un nivel por lista de precios, cada uno con su margen por defecto, su margen mínimo opcional y sus márgenes por categoría.

**Márgenes de productos** está en <span class="menu">Ventas › Productos</span>. Muestra los márgenes de cada producto y nivel, con el costo del que parten, el precio calculado y el precio mínimo:

![Márgenes de productos en los productos de Ventas](images/es/02_product_margins.png)

Cómo funcionan los niveles, los márgenes, el redondeo y los precios mínimos se explica en el manual de *Precios por margen*.

## Quién los ve

| Menú | Lo ven | Qué pueden hacer |
|---|---|---|
| Niveles de margen | El grupo *Gestionar márgenes y precios* | Crear y cambiar niveles, márgenes y redondeo. |
| Márgenes de productos | El grupo *Mostrar costo del producto* (quienes pueden ver los costos de los productos) | Leer los márgenes y precios. Los miembros de *Gestionar márgenes y precios* (que también ven los costos) además los cambian. |

Un vendedor sin esos permisos no ve ninguno de los dos menús: los márgenes y costos quedan fuera de su vista.

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando Ventas y Precios por margen están instalados.

**¿Cambia los precios o las órdenes de venta?**
No. Solo agrega los dos menús. Los precios los calcula *Precios por margen*; avisar o impedir ventas debajo del precio mínimo es tarea de *Control de precio mínimo en ventas*.

**Solo uso el Punto de venta.**
Entonces este enlace no se instala (necesita Ventas). *POS Minimum Price Control* agrega los mismos menús al Punto de venta.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
