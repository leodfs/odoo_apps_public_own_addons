---
title: Historial de costos de compra y kardex
subtitle: Del historial de costos de un producto a sus capas del kardex y a los cambios manuales de su costo de valoración, en un clic.
edition: Community y Enterprise
---

## Introducción

*Historial de costos de compra* muestra el **costo de adquisición** de un producto: lo que costó comprarlo, con impuestos, factura por factura. El **costo de valoración** (el que Odoo usa para valorizar el inventario, por ejemplo el promedio) tiene su propio historial: las capas del kardex de *Stock Product Cost Change Log* y los cambios manuales que guarda Odoo.

Este enlace gratuito pone los dos historiales a un clic de distancia, en la pestaña **Historial de costos** del producto.

### Qué incluye

| Función | Qué hace |
|---|---|
| Botón Historial de valoración | Abre las capas del kardex del producto (todas sus variantes), primero la más reciente, con la cantidad, el costo unitario, el valor y el costo resultante de cada movimiento. |
| Botón Cambios del costo de valoración | Abre los cambios manuales del costo de valoración (un costo escrito en el producto, una importación), tal como los guarda Odoo, con la fecha, el nuevo costo, la descripción y el usuario. |
| Mismos permisos | Cada botón se muestra solo a quienes pueden abrir lo que muestra. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Inventario, Compras, Facturación |
| Módulos propios que necesita | Historial de costos de compra y Stock Product Cost Change Log |
| Se instala solo con | Los dos módulos |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a los dos módulos que enlaza, y reinicia el servidor de Odoo.</li>
<li>Si los dos módulos ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Product Purchase Cost History - Kardex</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

## Uso

Abre un producto, pestaña **Historial de costos**. Los dos botones están junto a **Historial completo**:

![Los dos botones en la pestaña Historial de costos](images/es/01_button.png)

**Historial de valoración** abre las capas del kardex del producto, primero la más reciente. La columna **Costo resultante** da el costo de valoración que dejó cada movimiento: en el ejemplo, dos recepciones a 92,50 y 95,00 llevan el promedio a 94,08, las entregas salen a ese costo y la última línea es el costo corregido a mano a 94,20.

![Las capas del kardex del producto](images/es/02_layers.png)

**Cambios del costo de valoración** abre los cambios manuales del costo de valoración, primero el más reciente. El historial de costos no los registra otra vez: guarda solo lo que costó comprar el producto. El costo con que se crea un producto no aparece: no es un cambio.

![Los cambios manuales del costo de valoración](images/es/03_cost_changes.png)

## Quién ve los botones

| Botón | Lo ven |
|---|---|
| Historial de valoración | Los administradores de inventario y los usuarios con lectura en contabilidad (quienes pueden leer las capas del kardex). |
| Cambios del costo de valoración | Los administradores de inventario. |

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando los dos módulos están instalados.

**¿Por qué los dos costos son distintos?**
El costo de adquisición es el precio de la última factura con sus impuestos; el costo de valoración es el costo del inventario de Odoo (promedio, FIFO o estándar), sin impuestos y movido por cada recepción y entrega. Cada uno responde a una pregunta distinta: cuánto costó comprarlo y cuánto vale el inventario.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
