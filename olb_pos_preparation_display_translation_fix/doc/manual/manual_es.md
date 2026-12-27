---
title: Corrección de traducción de la pantalla de preparación
subtitle: El filtro de tiempo de la pantalla de cocina en español: Ahora, Hoy, Mañana y Próximos días en lugar de Now, Today, Tomorrow y Next days.
edition: Enterprise
---

## Introducción

La pantalla de preparación de Odoo 19 (la pantalla de cocina) escribe algunos de sus textos dentro de su código, adonde no llegan las traducciones de Odoo. En una interfaz en español, el filtro de tiempo del panel lateral queda en inglés: *Now*, *Today*, *Tomorrow* y *Next days*.

Este módulo gratuito muestra esos textos en el idioma del usuario de la pantalla. No cambia nada más: el filtro deja las mismas comandas que antes.

| Antes | Con el módulo |
|---|---|
| Now | Ahora |
| Today | Hoy |
| Tomorrow | Mañana |
| Next days | Próximos días |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | **Solo Enterprise** (en servidor propio u Odoo.sh): la pantalla de preparación es una función de Enterprise |
| Aplicaciones necesarias | La pantalla de preparación del punto de venta (`pos_enterprise`, de Odoo Enterprise) y el gratuito *POS Translation Fix* |
| Idiomas | Español (es, es_419, es_PE). Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con *POS Translation Fix*: descárgalo junto con él. Ya entre tus módulos, **se instala solo** cuando la pantalla de preparación y *POS Translation Fix* están instalados. Si ya lo estaban antes de que llegara, instálalo a mano: copia la carpeta del módulo en tu ruta de addons personalizados, reinicia el servidor y, en <span class="menu">Aplicaciones</span>, pulsa <span class="menu">Actualizar lista de aplicaciones</span>, busca **POS Preparation Display Translation Fix** y pulsa <span class="menu">Activar</span>.

No hay nada que configurar. La pantalla usa el idioma del usuario que la abre: ponlo en español en <span class="menu">Ajustes › Usuarios</span> (o en sus preferencias).

## En la pantalla de cocina

Abre una pantalla de preparación y su panel lateral (el icono a la izquierda de la barra superior). El filtro de tiempo muestra sus textos en español, cada uno con el número de comandas:

![El filtro de tiempo de la pantalla Bar en español](images/es/01_time_filter.png)

El filtro funciona como antes. **Hoy** deja las comandas de hoy:

![Hoy seleccionado](images/es/02_today.png)

## Preguntas frecuentes

**¿Cambia las comandas que deja el filtro?**
No. Solo se traducen los textos.

**¿Por qué Odoo no traduce estos textos?**
La pantalla de preparación de Odoo 19 los arma en su código, fuera de los archivos de traducción.

**¿Funciona con Odoo Community?**
No. La pantalla de preparación es parte de Odoo Enterprise.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura de pantalla. Personalizaciones a pedido.
