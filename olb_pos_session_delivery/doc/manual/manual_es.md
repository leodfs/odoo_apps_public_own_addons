---
title: POS Session Delivery
subtitle: Qué entrega de la sesión se llevó la mercadería de cada orden, cuando el punto de venta agrupa sus entregas al cierre.
edition: Community y Enterprise
---

## Introducción

Cuando las existencias del punto de venta se actualizan al cierre de la sesión (lo que Odoo hace por defecto), la mercadería vendida durante la sesión no sale orden por orden. Al cierre, Odoo la agrupa en una entrega por destino, y esas entregas no quedan vinculadas a las órdenes cuya mercadería llevan: la entrega solo conoce su sesión.

Eso alcanza para las existencias, pero no para un módulo que sigue una orden hasta su entrega y de vuelta: ¿qué entrega se llevó la mercadería de esta orden? ¿Qué órdenes lleva esta entrega? **POS Session Delivery** responde las dos, con la misma regla que usa el punto de venta para agrupar la mercadería. No tiene menú ni ajuste: se instala con los módulos que lo usan.

### Qué incluye

| Función | Qué hace |
|---|---|
| Como lo decide el punto de venta | La misma regla que el cierre de la sesión: las órdenes por enviar después y las que tienen una entrega propia no van en las entregas de la sesión; una entrega por destino. |
| El destino | La ubicación de cliente del cliente de la orden, si no el destino del tipo de operación del punto de venta. |
| En los dos sentidos | Desde una orden, la entrega de su sesión; desde una entrega de la sesión, sus órdenes. |
| Devoluciones aparte | Una devolución de la sesión (mercadería que vuelve) no lleva ninguna orden. |

### Para quién es

Es una base técnica. Llega con módulos como POS Stock Restrict, cuyo botón **Vendido sin existencias** aparece también en la entrega de la sesión.

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones necesarias | Punto de venta |
| Licencia | LGPL-3, gratis |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Se instala con los módulos que dependen de él. Para instalarlo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Entra a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Session Delivery</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Las entregas de una sesión

En el ejemplo, el Quiosco Mall vendió tres órdenes en una sesión: dos a clientes de paso y una al Hotel Los Andes, cuyo contacto tiene su propia ubicación de cliente, *Hoteles*. Al cierre, Odoo hizo dos entregas, una por destino. Abre la sesión en <span class="menu">Punto de venta › Órdenes › Sesiones</span> y haz clic en el botón inteligente **Recolecciones**:

![Las dos entregas de la sesión, una por destino](images/es/01_deliveries.png)

Cada entrega tiene la sesión como **Documento origen** y ninguna orden propia:

![Una entrega de la sesión: su documento origen es la sesión](images/es/02_delivery.png)

Con este módulo, la entrega a *Hoteles* sabe que lleva la orden del Hotel Los Andes, y la entrega a *Clientes* las otras dos órdenes. Los módulos que dependen de él usan ese vínculo; por ejemplo, POS Stock Restrict muestra en la entrega de la sesión lo que la caja vendió sin existencias en esas órdenes.

| Orden | ¿Va en una entrega de la sesión? | En cuál |
|---|---|---|
| Una orden normal | Sí | La que va a la ubicación de cliente de su cliente, si no al destino del tipo de operación. |
| Una orden por enviar después | No | Tiene una entrega propia cuando se envía. |
| Una orden con entrega propia (existencias actualizadas en tiempo real) | No | La suya. |
| Una devolución de la sesión | — | No lleva ninguna orden. |

## Para desarrolladores

| Método | Devuelve |
|---|---|
| `pos.order._get_pos_session_deliveries()` | Las entregas de sus sesiones que se llevaron la mercadería de estas órdenes. |
| `stock.picking._get_pos_session_delivery_orders()` | Las órdenes cuya mercadería se llevó esta entrega de una sesión. |
| `pos.order._pos_session_delivery_destination()` | A dónde lleva la entrega de la sesión la mercadería de esta orden. |
| `pos.order._goes_in_pos_session_delivery()` | Si la mercadería de esta orden sale en una entrega de su sesión. |

## Preguntas frecuentes

**Mi punto de venta actualiza las existencias en tiempo real.**
Entonces cada orden tiene su propia entrega y este módulo no le encuentra una entrega de la sesión; para ti no cambia nada.

**¿Cambia cómo agrupa Odoo las entregas?**
No. Solo lee lo que Odoo hizo.

**¿Funciona con Odoo Community?**
Sí. Punto de venta está en Community.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, una captura de pantalla. Personalizaciones a pedido.
