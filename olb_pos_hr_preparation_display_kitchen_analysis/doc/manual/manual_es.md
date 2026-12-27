---
title: Análisis de cocina por empleado
subtitle: El análisis de cocina por empleado: los pedidos de cocina muestran el empleado que envió el pedido desde la caja, con una agrupación por empleado.
edition: Enterprise
---

## Introducción

*POS Preparation Display Kitchen Analysis* muestra los pedidos de la pantalla de preparación en el backend. Con el inicio de sesión de empleados de la pantalla de preparación, Odoo ya registra en cada pedido de cocina el empleado que lo envió desde la caja, pero el backend no lo muestra. Este módulo gratuito añade ese empleado a los pedidos de cocina del análisis de cocina, con una búsqueda y una agrupación por empleado.

### Qué incluye

| Función | Qué hace |
|---|---|
| Empleado responsable | El empleado que Odoo registra en cada pedido de cocina, en la lista y el formulario de <span class="menu">Punto de venta › Órdenes › Cocina › Pedidos de cocina</span>. |
| Búsqueda y agrupación | Busca los pedidos de cocina por empleado y agrúpalos con **Empleado**. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 18.0 |
| Edición | **Solo Enterprise** (en servidor propio u Odoo.sh): la pantalla de preparación es una función de Enterprise |
| Aplicaciones necesarias | *POS Preparation Display Kitchen Analysis* y el inicio de sesión de empleados de la pantalla de preparación (`pos_hr_preparation_display`, de Odoo Enterprise, que se instala con el inicio de sesión de empleados del punto de venta) |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons personalizados (o añádela a tu repositorio de Odoo.sh) y reinicia el servidor.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, pulsa <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Preparation Display Kitchen Analysis HR</strong> y pulsa <span class="menu">Activar</span>.</li>
</ol>

No hay nada que configurar. La demo de este manual es el bistró *La Ribera*: los mozos Martín Salazar y Carolina Ríos inician sesión en la caja con su PIN y envían los 19 pedidos del servicio de almuerzo a las pantallas Cocina y Bar.

## Pedidos de cocina por empleado

En <span class="menu">Punto de venta › Órdenes › Cocina › Pedidos de cocina</span>, abre las opciones de búsqueda y elige **Agrupar por › Empleado**:

![Los pedidos de cocina agrupados por empleado: 9 enviados por Carolina, 10 por Martín](images/es/01_by_employee.png)

En el formulario de un pedido de cocina, **Responsible employee** (campo de Odoo, que Odoo 18 deja en inglés) es el empleado que lo envió:

![Un pedido de cocina enviado por Carolina](images/es/02_order.png)

## Preguntas frecuentes

**¿Qué empleado es?**
El que tenía la sesión abierta en la caja cuando se envió el pedido, como lo registra Odoo en el pedido de cocina. Sin inicio de sesión de empleados, el campo queda vacío.

**¿Es el empleado que preparó el pedido?**
No, el que lo envió.

**¿Muestra los minutos por etapa por empleado?**
En Odoo 18 no. La versión del análisis de cocina para Odoo 19 guarda los minutos de cada etapa, y su módulo HR los agrupa por empleado.

**¿Funciona con Odoo Community?**
No. La pantalla de preparación es parte de Odoo Enterprise.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura de pantalla. Personalizaciones a pedido.
