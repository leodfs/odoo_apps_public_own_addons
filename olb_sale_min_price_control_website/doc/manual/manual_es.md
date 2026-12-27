---
title: Control de precio mínimo en ventas - Tienda en línea
subtitle: La tienda en línea vende a los precios que la empresa le puso; las órdenes web confirmadas debajo del mínimo se revisan después.
edition: Community y Enterprise
---

## Introducción

En modo restrictivo, *Control de precio mínimo en ventas* detiene toda cotización debajo del precio mínimo hasta que un usuario autorizado apruebe sus precios. Una tienda en línea no puede esperar eso: el cliente paga en el momento, a los precios de la tienda, que puso la propia empresa en sus listas de precios (una promoción, un precio de tienda más bajo que el de lista).

Este enlace gratuito, que se instala solo con *Control de precio mínimo en ventas* y *Comercio electrónico* cuando está entre tus módulos, deja que la tienda venda a sus precios y hace revisar después las órdenes debajo del mínimo. Cualquier cambio que haga un vendedor desde el backend vuelve a activar el control.

### Qué incluye

| Función | Qué hace |
|---|---|
| El pago nunca se bloquea | Los carritos que los clientes abren en la tienda quedan marcados como *Pago en la tienda*. Se pagan y se confirman a los precios de la tienda, aunque estén debajo del mínimo. |
| Revisión posterior | Una orden web confirmada con una línea debajo del mínimo genera una actividad *Revisar los precios debajo del mínimo* para su vendedor, con las líneas y sus mínimos. |
| Cambios del backend controlados | Un carrito que cambia un vendedor sin permiso para vender debajo del mínimo, o con líneas traídas de otra orden, pierde la marca: se controla como cualquier cotización y no se puede pagar en línea hasta que se apruebe. |
| Solo la tienda marca un carrito | La marca la pone la tienda al crear el carrito, nunca un usuario ni una importación: poner un sitio web en una orden del backend no la exime. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (local u Odoo.sh) |
| Aplicaciones de Odoo | Ventas, Comercio electrónico |
| Módulos propios que necesita | Control de precio mínimo en ventas |
| Se instala solo con | Control de precio mínimo en ventas y Comercio electrónico |
| Precio | Gratis |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

Odoo Apps no lo descarga con los módulos que enlaza: descárgalo junto con ellos (es gratuito). Una vez entre tus módulos, Odoo lo instala solo en cuanto están instalados.

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o súbela a tu repositorio de Odoo.sh), junto a Sale Minimum Price Control, y reinicia el servidor de Odoo.</li>
<li>Si Sale Minimum Price Control y Comercio electrónico ya estaban instalados antes de copiar la carpeta, ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>Sale Minimum Price Control - Website</strong> y haz clic en <span class="menu">Activar</span> una vez.</li>
</ol>

No hay nada que configurar: el modo (informativo o restrictivo) y el grupo *Vender debajo del precio mínimo* son los de *Control de precio mínimo en ventas*. La actividad de revisión va al vendedor de la orden; si no tiene, al vendedor del sitio web (<span class="menu">Sitio web › Configuración › Ajustes</span>) o, si no, al líder de su equipo de ventas.

## El cliente compra en la tienda

En diciembre la tienda vende el taladro inalámbrico con 20 % de descuento, con su lista de precios *Tienda en línea*: 711,88 sin impuestos, debajo de su mínimo de 821,40. El cliente lo agrega al carrito:

![El carrito, al precio de la tienda](images/es/01_cart.png)

y sigue el proceso de compra como siempre, hasta el pago:

![El paso del pago](images/es/02_payment.png)

El pago se acepta y la orden se confirma, como en cualquier tienda:

![La orden pagada y confirmada](images/es/03_paid.png)

## El vendedor revisa la orden

En el backend, la orden confirmada muestra en rojo su línea debajo del mínimo, y su vendedor tiene una actividad **Revisar los precios debajo del mínimo**, con cada línea, su precio y su mínimo. El historial de la orden también los guarda.

![La actividad de revisión de la orden web](images/es/04_review.png)

La casilla **Pago en la tienda** (pestaña *Otra información*) indica que la orden es un carrito de la tienda. Nadie puede marcarla a mano.

![Pago en la tienda en la orden](images/es/05_web_checkout.png)

La revisión no deshace nada: sirve para que el equipo revise los precios de la tienda (una promoción demasiado fuerte, una lista de precios que corregir) y actúe sobre la orden si hace falta.

## Un carrito cambiado en el backend

Algunos carritos los completa un vendedor: un descuento para un cliente, una línea agregada por teléfono. Cuando un usuario sin permiso para vender debajo del mínimo cambia las líneas de un carrito (un precio, un descuento, un descuento global, una recompensa, una línea agregada o quitada), o se traen a él líneas de otra orden, el carrito deja los precios de la tienda. En el ejemplo, el vendedor dio un descuento global de 5 % a un carrito que ya tenía el taladro al precio de la tienda:

![El carrito cambiado por el vendedor, debajo del mínimo](images/es/06_changed.png)

El historial de la orden lo indica:

![El mensaje en el historial](images/es/07_message.png)

Desde entonces el carrito se controla como cualquier cotización. Su cliente puede seguir el proceso de compra, pero el pago se rechaza hasta que un usuario autorizado apruebe los precios:

![El pago rechazado hasta que se aprueben los precios](images/es/08_waiting.png)

Una vez aprobados los precios (botón **Aprobar precios**), el cliente paga y la orden se confirma.

| Cambio | Marca *Pago en la tienda* |
|---|---|
| La propia tienda (cantidades, sus precios, sus recompensas, un carrito abandonado de la tienda que se fusiona con otro) | Se mantiene. |
| Un usuario autorizado a vender debajo del mínimo | Se mantiene: ese usuario puede vender debajo del mínimo. |
| Cualquier otro usuario de la empresa que cambia las líneas | Se quita; queda un mensaje en el historial. |
| Líneas traídas de una orden que no es un carrito de la tienda | Se quita. |
| La tienda vuelve a poner sus precios después | No vuelve: el camino de vuelta es una aprobación. |

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No, pero tienes que descargarlo: Odoo Apps no lo trae con los módulos que enlaza. Una vez entre tus módulos, Odoo lo instala solo cuando Control de precio mínimo en ventas y Comercio electrónico están instalados.

**¿Y si quiero que la tienda nunca venda debajo del mínimo?**
Mantén los precios de las listas de la tienda en el mínimo o por encima. Las actividades de revisión te avisan cuando una promoción baja de él.

**¿Funciona en modo informativo?**
Sí. En modo informativo ninguna orden se bloquea; una orden web confirmada debajo del mínimo igual genera su actividad de revisión.

**¿Un vendedor puede marcar una orden como carrito de la tienda?**
No. Solo la tienda marca los carritos que crea.

## Soporte

Preguntas, instalación, personalizaciones y traducciones: escribe a **{{support}}**, {{author}}. Indica tu versión de Odoo y, si es un problema, envía una captura de pantalla.
