---
title: Categoría (marca) en la búsqueda de productos de Compras
subtitle: La categoría (o marca) de cada producto en la búsqueda de productos de las solicitudes de cotización y órdenes de compra, y la búsqueda por ella.
edition: Community y Enterprise
---

## Introducción

*Categoría (marca) en la búsqueda de productos* muestra la categoría de cada producto (normalmente su marca) como una etiqueta en la búsqueda de productos, y encuentra los productos por ella, con varias palabras en cualquier orden. Este enlace gratuito lo activa en las líneas de las solicitudes de cotización y órdenes de compra.

### Qué incluye

| Función | Qué hace |
|---|---|
| La marca en el desplegable | La columna **Producto** de las líneas de compra (y el formulario de la línea) muestra el nombre, la referencia interna y la etiqueta de la categoría de cada producto. |
| Búsqueda por marca | Escribir la marca muestra sus productos; marca y nombre se escriben en cualquier orden (*mann filtro*, *filtro mann*). |
| Códigos del proveedor | Si el proveedor tiene su propio nombre o código del producto, el desplegable los sigue mostrando, con la etiqueta de la marca, y sigue encontrando el producto por ellos. |
| Documentos sin cambios | La descripción de la línea, la factura de proveedor y los documentos conservan el nombre de Odoo, sin la marca. |
| Ajustes de la empresa de la orden | En una base con varias empresas rigen los ajustes de la empresa de la orden de compra. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Compras |
| Módulos propios que necesita | Categoría (marca) en la búsqueda de productos |
| Se instala solo con | Compras y Categoría (marca) en la búsqueda de productos |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Es un módulo de enlace. Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados Compras y Categoría (marca) en la búsqueda de productos.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a Product Search Category Display, y reinicia el servidor de Odoo.</li>
<li>Si Compras y Product Search Category Display ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Purchase Search Category Display</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

Los ajustes (mostrar la categoría, buscar por ella, qué parte de la categoría) están en <span class="menu">Ajustes › Ajustes generales › Búsqueda de productos</span> y se explican en el manual de *Categoría (marca) en la búsqueda de productos*.

## En la solicitud de cotización

En una línea de la solicitud de cotización, escribe en la columna **Producto**. *filtro mann* muestra los filtros de MANN FILTER, cada uno con su referencia interna y su marca como etiqueta:

![filtro mann muestra los filtros de MANN FILTER](images/es/01_brand.png)

Al elegirlo, la línea toma la descripción de Odoo (o el nombre y código del proveedor, como hace Odoo), sin la marca; lo mismo la factura de proveedor:

![La línea de compra conserva la descripción de Odoo](images/es/02_line.png)

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando Compras y Categoría (marca) en la búsqueda de productos están instalados.

**¿Puedo seguir buscando por el código del producto del proveedor?**
Sí. Los códigos y nombres del proveedor (pestaña *Compra* del producto) se encuentran y se muestran como en Odoo.

**¿Dónde más aparece la marca?**
En las cotizaciones y órdenes de venta con *Sale Search Category Display*, y en el Punto de venta con *POS Product Category Display*.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
