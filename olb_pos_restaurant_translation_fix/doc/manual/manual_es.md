---
title: POS Restaurant Translation Fix
subtitle: Los textos del restaurante que Odoo 19 deja en inglés, mostrados en el idioma del cajero.
edition: Community y Enterprise
---

## Introducción

Dos textos del restaurante del punto de venta de Odoo 19.0 se quedan en inglés sea cual sea el idioma del cajero: la etiqueta de los comensales en la comanda de cocina (*Guest:*) y el botón para regresar de la pantalla de división de cuenta (*Back*). Odoo los escribe dentro del código, adonde no llegan sus traducciones.

Este módulo gratuito, la parte de restaurante de *POS Translation Fix*, hace traducibles esos textos e incluye su traducción al español. No cambia ningún comportamiento: la comanda y la división de cuenta funcionan igual. Se instala solo cuando el restaurante y *POS Translation Fix* están instalados, siempre que esté entre tus módulos: descárgalo también.

### Qué incluye

| Dónde | Odoo muestra | Con el módulo |
|---|---|---|
| Comensales en la comanda de cocina | Guest: 4 | Comensales: 4 |
| Botón para regresar de la división de cuenta | Back | Regresar |

### Para quién es

Restaurantes, cafeterías y bares que trabajan en español con el punto de venta, sus comandas y la división de cuenta.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Aplicaciones necesarias | Punto de venta con el restaurante (`pos_restaurant`) |
| Módulos necesarios | *POS Translation Fix*, del mismo autor |
| Idiomas | Español (es, es_419, es_PE). Otros idiomas a pedido. |
| Precio | Gratis |

### Instalación

<ol class="steps">
<li>Copia la carpeta del módulo y la de <em>POS Translation Fix</em> en tu ruta de addons personalizados (o añádelas a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span> y pulsa <span class="menu">Actualizar lista de aplicaciones</span>. Odoo Apps no lo descarga con <em>POS Translation Fix</em>: descárgalo junto con él. Ya entre tus módulos, se instala solo cuando el restaurante y <em>POS Translation Fix</em> están instalados; si no, busca <strong>POS Restaurant Translation Fix</strong> y pulsa <span class="menu">Activar</span>.</li>
<li>Comprueba que el español esté activo (<span class="menu">Ajustes › Idiomas</span>).</li>
<li>Recarga el punto de venta en el navegador de cada caja, para que cargue los nuevos textos.</li>
</ol>

### Qué crea la instalación

Nada en la base de datos: ningún menú, ajuste, modelo ni permiso. Al desinstalarlo vuelven los textos nativos.

## Qué ve el cajero

Las capturas vienen de un restaurante de demostración en español, *La Ribera*.

### 1. Los comensales en la comanda de cocina

Cuando una mesa con comensales se envía a cocina (**Ordenar**), la comanda imprime los comensales como **Comensales: 4**. Es la comanda de todas las impresoras de preparación, y la de las comandas que se muestran en la caja.

![La comanda de la mesa 2 con Comensales: 4](images/es/02_kitchen_guests.png)

### 2. El botón para regresar de la división de cuenta

Con **Permitir dividir la cuenta** activo en el punto de venta, el menú **⋮** de una mesa ofrece **Dividir**. El botón que vuelve a la orden, arriba a la izquierda, dice **Regresar**. En pantallas pequeñas Odoo muestra solo su flecha, como antes.

![La pantalla de división de cuenta con el botón Regresar](images/es/03_split_back.png)

## Referencia

| Elemento | Valor |
|---|---|
| Permisos, ajustes, acciones planificadas, reportes | Ninguno. |
| Archivos de traducción | Español de Latinoamérica y de Perú: *Comensales:*, *Regresar*. Español de España: *Comensales:*, *Atrás*. |
| Sin conexión | Los textos son parte de los archivos del punto de venta, así que también se traducen sin conexión. |

## Preguntas frecuentes

**¿Cambia la comanda de cocina?**
Solo la etiqueta de los comensales. El resto de la comanda es de Odoo.

**Lo instalé y sigo viendo inglés.**
Recarga el punto de venta en el navegador (la caja guarda sus archivos en caché), comprueba que el español esté activo y que el usuario de Odoo que abre el punto de venta tenga el español como idioma.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
