---
title: Precio mínimo fuera del autopedido
subtitle: El quiosco y el menú móvil del punto de venta nunca cargan los precios mínimos de los productos, y sus órdenes nunca se rechazan.
edition: Community y Enterprise
---

## Introducción

**POS Minimum Price Control** carga en la caja el precio mínimo de cada producto, para controlar los descuentos también sin conexión. El autopedido del punto de venta (el **quiosco** y el **menú móvil** con código QR) carga los productos sin iniciar sesión, en el teléfono del cliente o en una pantalla de la tienda.

Sin este puente, esos datos podrían incluir los precios mínimos: el margen más bajo que la empresa acepta quedaría a la vista de clientes y visitantes. Este puente gratuito, que se instala solo con los dos módulos cuando está entre los tuyos, **deja los precios mínimos fuera de lo que cargan el quiosco y el menú móvil**. Las cajas de la empresa los siguen cargando como siempre.

### Qué incluye

| Función | Qué hace |
|---|---|
| Mínimos ocultos | El quiosco y el menú móvil cargan los productos y sus precios, nunca los precios mínimos. |
| Las cajas, igual | Las cajas de la empresa siguen cargando los mínimos para controlar las líneas. |
| Órdenes del autopedido | Tienen el precio que pone el servidor y nunca se rechazan, ni en la caja ni en el servidor, las pague quien las pague. |
| Revisión | Una orden del autopedido debajo del mínimo siempre se marca y genera una actividad para el responsable de precios mínimos, en los dos modos. |
| Nada que configurar | Se instala solo con POS Minimum Price Control y el autopedido del punto de venta cuando está entre tus módulos: descárgalo también. No tiene campos, menús ni ajustes propios. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta, con el autopedido (*pos_self_order*) |
| Módulos requeridos | POS Minimum Price Control |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con los dos módulos: descárgalo junto con ellos. Ya entre tus módulos, se instala solo en cuanto están instalados los dos. Si ya lo estaban antes de que llegara, instálalo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Minimum Price Control - Self-Order</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

No tiene ajustes propios. El autopedido se activa en los ajustes del punto de venta (sección **Autopedido**: menú QR o quiosco), y el control de precios mínimos en la sección **Precios** (POS Minimum Price Control).

## Cómo se ve

En la demo de Cumbre Outdoor, la tienda publica su menú QR. El cliente ve los productos y sus precios de venta, como siempre:

![El menú móvil de la tienda: productos y precios, sin precios mínimos](images/es/01_mobile_menu.png)

Los precios mínimos (por ejemplo, 30,00 para el filtro de agua o 92,50 para la casaca impermeable) no viajan al teléfono: no están en la página ni en los datos que carga.

## Las órdenes del autopedido

El cliente no puede cambiar precios ni dar descuentos en el autopedido: el servidor pone el precio de cada línea. Por eso sus órdenes **nunca se rechazan** por el precio mínimo, ni cuando la caja las cobra ni en el servidor.

Si una orden del autopedido queda debajo del mínimo (por ejemplo, porque una lista de precios o una promoción baja el precio), la orden se marca **Debajo del precio mínimo** y el responsable de precios mínimos del punto de venta recibe una actividad para revisarla, sea cual sea el modo.

## Preguntas frecuentes

**¿Las cajas dejan de controlar los mínimos?**
No. Solo el quiosco y el menú móvil dejan de cargarlos.

**¿Quién recibe la actividad?**
El **Responsable de precios mínimos** del punto de venta o, si está vacío, el usuario que abrió la sesión.

**¿Funciona con Odoo Community?**
Sí. Necesita la aplicación Punto de venta con el autopedido.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, envía una captura de pantalla. Personalizaciones a pedido.
