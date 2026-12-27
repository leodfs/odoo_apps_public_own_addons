---
title: Categoría (marca) en la búsqueda de productos de Ventas
subtitle: La categoría (o marca) de cada producto en la búsqueda de productos de las cotizaciones y órdenes de venta, y la búsqueda por ella.
edition: Community y Enterprise
---

## Introducción

*Categoría (marca) en la búsqueda de productos* muestra la categoría de cada producto (normalmente su marca) como una etiqueta en la búsqueda de productos, y encuentra los productos por ella, con varias palabras en cualquier orden. Este enlace gratuito lo activa en las líneas de las cotizaciones y órdenes de venta.

### Qué incluye

| Función | Qué hace |
|---|---|
| La marca en el desplegable | La columna **Producto** de las líneas de la orden (y el formulario de la línea) muestra el nombre, la referencia interna y la etiqueta de la categoría de cada producto. |
| Búsqueda por marca | Escribir la marca muestra sus productos; marca y nombre se escriben en cualquier orden (*mobil aceite*, *aceite mobil*). |
| Documentos sin cambios | La descripción de la línea, la factura y los comprobantes electrónicos conservan el nombre de Odoo, sin la marca. |
| Ajustes de la empresa de la orden | En una base con varias empresas rigen los ajustes de la empresa de la cotización. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Ventas |
| Módulos propios que necesita | Categoría (marca) en la búsqueda de productos |
| Se instala solo con | Ventas y Categoría (marca) en la búsqueda de productos |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Es un módulo de enlace. Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados Ventas y Categoría (marca) en la búsqueda de productos.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a Product Search Category Display, y reinicia el servidor de Odoo.</li>
<li>Si Ventas y Product Search Category Display ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Sale Search Category Display</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

Los ajustes (mostrar la categoría, buscar por ella, qué parte de la categoría) están en <span class="menu">Ajustes › Ajustes generales › Búsqueda de productos</span> y se explican en el manual de *Categoría (marca) en la búsqueda de productos*.

## En la cotización

En una línea de la cotización, escribe en la columna **Producto**. Escribir una marca, *castrol*, muestra sus productos, cada uno con su referencia interna en gris y su marca como etiqueta:

![castrol muestra los productos de CASTROL](images/es/01_brand.png)

Escribe la marca y una palabra del nombre, en cualquier orden: *aceite mobil* deja solo el aceite de MOBIL, aunque el de CASTROL tenga el mismo nombre.

![aceite mobil encuentra solo el aceite de MOBIL](images/es/02_words.png)

Al elegirlo, la línea toma la descripción de Odoo, sin la marca; lo mismo la factura y sus documentos:

![La línea conserva la descripción de Odoo](images/es/03_line.png)

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando Ventas y Categoría (marca) en la búsqueda de productos están instalados.

**¿Dónde más aparece la marca?**
En las líneas de las órdenes de compra con *Purchase Search Category Display*, y en el Punto de venta con *POS Product Category Display*. Las plantillas de cotización, las listas sueltas de líneas de venta y las facturas conservan la búsqueda de productos de Odoo.

**¿Puedo buscar por una referencia interna o un código de barras completos?**
Sí: da solo ese producto, como en Odoo.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
