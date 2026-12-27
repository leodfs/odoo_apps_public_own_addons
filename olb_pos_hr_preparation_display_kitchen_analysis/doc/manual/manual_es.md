---
title: Análisis de cocina por empleado
subtitle: El análisis de cocina por empleado: cada pedido de cocina y su historial de etapas guardan el empleado que envió el pedido desde la caja.
edition: Enterprise
---

## Introducción

*POS Preparation Display Kitchen Analysis* muestra los pedidos de la pantalla de preparación en el backend, con los minutos que cada pedido pasó en cada etapa. Con el inicio de sesión de empleados del punto de venta, cada pedido lo envía un empleado conocido: este módulo gratuito lleva ese empleado al análisis de cocina, para que el responsable compare los tiempos de servicio de las mesas de cada mozo.

Se instala solo cuando está entre tus módulos (descárgalo también) y no necesita ningún ajuste.

### Qué incluye

| Función | Qué hace |
|---|---|
| Empleado responsable | Cada pedido de cocina guarda el empleado de la orden del punto de venta cuando llegó a la pantalla de preparación. Un cambio posterior de cajero en la orden no lo cambia. |
| Pedidos de cocina por empleado | El empleado en la lista y el formulario de <span class="menu">Punto de venta › Órdenes › Cocina › Pedidos de cocina</span>, la búsqueda por empleado y la agrupación **Empleado**. |
| Tiempo por etapa por empleado | El **Historial de etapas** y el **Tiempo promedio por etapa** guardan el empleado de cada pedido de cocina, también después de que Odoo borra el pedido, con la agrupación **Empleado**. |
| Historial ya escrito | Al instalar, el historial de etapas ya escrito recibe el empleado de su pedido. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | **Solo Enterprise** (en servidor propio u Odoo.sh): la pantalla de preparación es una función de Enterprise |
| Aplicaciones necesarias | *POS Preparation Display Kitchen Analysis* y el inicio de sesión de empleados del punto de venta (`pos_hr`) |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con *POS Preparation Display Kitchen Analysis*: descárgalo junto con él. Ya entre tus módulos, **se instala solo** cuando *POS Preparation Display Kitchen Analysis* y el inicio de sesión de empleados del punto de venta (`pos_hr`) están instalados. Si ya lo estaban antes de que llegara, instálalo a mano: copia la carpeta del módulo en tu ruta de addons personalizados, reinicia el servidor y, en <span class="menu">Aplicaciones</span>, pulsa <span class="menu">Actualizar lista de aplicaciones</span>, busca **POS Preparation Display Kitchen Analysis HR** y pulsa <span class="menu">Activar</span>.

La demo de este manual es el bistró *La Ribera*: los mozos Martín Salazar y Carolina Ríos inician sesión en la caja con su PIN y envían los 19 pedidos del servicio de almuerzo a las pantallas Cocina y Bar.

## Pedidos de cocina por empleado

En <span class="menu">Punto de venta › Órdenes › Cocina › Pedidos de cocina</span>, abre las opciones de búsqueda y elige **Agrupar por › Empleado**:

![Los pedidos de cocina agrupados por empleado: 10 enviados por Martín, 9 por Carolina, con su tiempo de finalización promedio](images/es/01_by_employee.png)

El tiempo de finalización de cada grupo es el promedio de sus pedidos: 16 minutos para las mesas de Martín, 17 para las de Carolina.

En el formulario de un pedido de cocina, **Empleado responsable** es el empleado que lo envió:

![Un pedido de cocina enviado por Carolina](images/es/02_order.png)

## Tiempo por etapa por empleado

En <span class="menu">Punto de venta › Órdenes › Cocina › Tiempo promedio por etapa</span> (o en **Historial de etapas**), elige **Agrupar por › Empleado**:

![Los minutos promedio en una etapa de los pedidos de cada mozo: 4,8 para Carolina, 4,4 para Martín](images/es/03_time_by_employee.png)

Abre cada empleado por **Pantalla de preparación** y **Etapa** para ver en qué estación esperaron sus pedidos. Como en el análisis de cocina, solo se promedian los pedidos que salieron de una etapa.

## Preguntas frecuentes

**¿Qué empleado es?**
El que tenía la sesión abierta en la caja cuando se envió el pedido, como en la orden del punto de venta. Sin inicio de sesión de empleados, el campo queda vacío.

**¿Es el empleado que preparó el pedido?**
No, el que lo envió. Para saber quién lo preparó, los cocineros se identifican en la pantalla con *POS Preparation Display Employee*.

**¿Y los pedidos enviados antes del módulo?**
Al instalar, el historial de etapas ya escrito recibe el empleado de su pedido.

**¿Funciona con Odoo Community?**
No. La pantalla de preparación es parte de Odoo Enterprise.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura de pantalla. Personalizaciones a pedido.
