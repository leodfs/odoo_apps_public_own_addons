---
title: POS Restaurant Translation Fix
subtitle: El texto del restaurante que Odoo 18 deja en inglés, mostrado en el idioma del cajero.
edition: Community y Enterprise
---

## Introducción

Cuando se edita el plano del restaurante en la caja, eliminar un piso pide una confirmación en una ventana cuyo título Odoo 18.0 escribe en inglés, *Removing floor Terraza*, sea cual sea el idioma del cajero. Odoo arma ese título dentro del código, adonde no llegan sus traducciones.

Este módulo gratuito, la parte de restaurante de *POS Translation Fix*, hace traducible ese título e incluye su traducción al español. No cambia ningún comportamiento: la ventana, sus botones y la eliminación del piso funcionan igual. Se instala solo cuando el restaurante y *POS Translation Fix* están instalados, siempre que esté entre tus módulos: descárgalo también.

### Qué incluye

| Dónde | Odoo muestra | Con el módulo |
|---|---|---|
| Título de la ventana que confirma la eliminación de un piso | Removing floor Terraza | Eliminar el piso Terraza |

### Para quién es

Restaurantes, cafeterías y bares que trabajan en español con el punto de venta y su plano de mesas.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 18.0 |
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
<li>Recarga el punto de venta en el navegador de cada caja, para que cargue el nuevo texto.</li>
</ol>

### Qué crea la instalación

Nada en la base de datos: ningún menú, ajuste, modelo ni permiso. Al desinstalarlo vuelve el texto nativo.

## Qué ve el cajero

La captura viene de un restaurante de demostración en español, *La Ribera*, con los pisos *Salón* y *Terraza*.

<ol class="steps">
<li>En la caja, abre el menú <strong>☰</strong> y elige <strong>Editar mapa</strong>.</li>
<li>Selecciona el piso (<em>Terraza</em>) y pulsa el botón de la papelera del piso.</li>
<li>La ventana de confirmación se titula <strong>Eliminar el piso Terraza</strong>. El mensaje de Odoo que aparece debajo no cambia.</li>
</ol>

![La confirmación de la eliminación del piso Terraza, con su título en español](images/es/01_remove_floor.png)

## Referencia

| Elemento | Valor |
|---|---|
| Permisos, ajustes, acciones planificadas, reportes | Ninguno. |
| Archivos de traducción | Español de Latinoamérica y de Perú: *Eliminar el piso %s*. Español de España: *Eliminar la sala %s*, la palabra que Odoo usa allí para un piso. |
| Odoo 19 | Odoo 19 ya traduce este título; la versión 19.0 del módulo cubre otros textos del restaurante. |

## Preguntas frecuentes

**¿Cambia el funcionamiento del plano?**
No. Solo el título de la ventana.

**Lo instalé y sigo viendo inglés.**
Recarga el punto de venta en el navegador (la caja guarda sus archivos en caché), comprueba que el español esté activo y que el usuario de Odoo que abre el punto de venta tenga el español como idioma.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
