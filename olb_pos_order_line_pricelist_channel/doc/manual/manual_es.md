---
title: Lista de precios por línea con canales en el punto de venta
subtitle: Una lista de precios que solo vende sus productos se ofrece en una línea solo para los productos que vende, en la caja y en el servidor.
edition: Community y Enterprise
---

## Introducción

Con **POS Pricelist Channel**, una lista de precios marcada con **Solo vender sus productos** vende solo los productos a los que llegan sus reglas: la lista de Rappi para la hidratación, la linterna y las medias; la de PedidosYa para la ropa. Con **POS Order Line Pricelist**, el cajero elige la lista de precios de cada línea.

Juntos, sin este puente, la comparación de una línea ofrecería la lista de Rappi para una bolsa de dormir que Rappi no vende. Este puente gratuito, que se instala solo con los dos módulos cuando está entre los tuyos, aplica las reglas del canal a la lista de precios de cada línea.

### Qué incluye

| Función | Qué hace |
|---|---|
| Solo lo que vende la lista | En un punto de venta con **Vender solo lo que permite la lista de precios**, una lista con **Solo vender sus productos** se ofrece para una línea solo cuando una de sus reglas vigentes llega al producto (por variante, producto, categoría con sus subcategorías o una regla global), sea cual sea su cantidad mínima. |
| Las mismas reglas que la pantalla de productos | La caja usa las reglas con las que POS Pricelist Channel muestra los productos, también sin conexión. |
| Validado en el servidor | Una línea que llega con esa lista para un producto que no vende (datos cambiados sin conexión, una llamada manipulada) conserva su precio, que ya se cobró, pierde la lista y la orden lo anota en su historial. |
| Devoluciones | Una devolución conserva la lista de la línea que devuelve, aunque la regla ya no exista. |
| Nada que instalar a mano | Se instala solo con POS Order Line Pricelist y POS Pricelist Channel cuando está entre tus módulos: descárgalo también. No tiene campos, menús ni ajustes propios. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta |
| Módulos requeridos | POS Order Line Pricelist, POS Pricelist Channel |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con los dos módulos: descárgalo junto con ellos. Ya entre tus módulos, se instala solo en cuanto están instalados los dos. Si ya lo estaban antes de que llegara, instálalo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Order Line Pricelist Channel</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

No tiene ajustes propios. Sigue los de los dos módulos:

| Ajuste | Dónde | Qué decide |
|---|---|---|
| Lista de precios por línea | Ajustes del punto de venta, Precios (POS Order Line Pricelist) | El cajero elige la lista de precios de una línea. |
| Vender solo lo que permite la lista de precios | La misma sección (POS Pricelist Channel) | Activa la restricción de los canales en el punto de venta. Sin ella, todas las listas disponibles se ofrecen para todas las líneas. |
| Solo vender sus productos | El formulario de la lista de precios (POS Pricelist Channel) | La lista vende solo los productos a los que llegan sus reglas. |

La caja carga las listas y sus reglas al abrirse: recárgala después de un cambio.

## En la caja

### Un producto que la lista no vende

En la demo de Cumbre Outdoor, la lista **Rappi** vende la categoría Hidratación, la linterna y las medias, y **PedidosYa** la ropa. Para la bolsa de dormir, la comparación ofrece **Precio público**, **Mayorista**, **Club Sendero** y **Distribuidor**, ni Rappi ni PedidosYa:

![La bolsa de dormir: no se ofrecen Rappi ni PedidosYa](images/es/01_not_offered.png)

### Un producto que sí vende

Las medias de trekking están en las dos listas. Para 12 pares, la misma comparación ofrece también **Rappi** (16,09 por par) y **PedidosYa** (15,79), cada una con su precio:

![Las medias: se ofrecen Rappi y PedidosYa](images/es/02_offered.png)

Con **Preguntar la lista de precios al agregar un producto**, un producto para el que solo queda la lista de la orden se agrega sin preguntar.

### La lista de la orden sigue mandando

La lista de precios de la orden sigue decidiendo qué productos puede tener la orden y cómo se paga (POS Pricelist Channel). La lista de una línea solo pone el precio de esa línea: sus métodos de pago permitidos no restringen la orden.

## En el servidor

Cuando llega la orden, el servidor valida cada línea con lista propia con las reglas vigentes en la fecha de la orden. Una línea cuya lista no vende su producto conserva el precio cobrado, pierde la lista (la línea sigue entonces la lista de la orden en los reportes) y la orden lo anota en su historial.

En la demo, un par de medias se cobró sin conexión con la lista **Rappi** justo cuando el administrador quitó las medias de esa lista. Al llegar, la línea conserva su precio de 16,09 pero queda con la lista de la orden (*Precio público*), y el historial explica por qué:

![La orden anota la lista quitada](images/es/03_server.png)

Los puntos de venta sin **Vender solo lo que permite la lista de precios** y las órdenes de autoservicio (quiosco, menú QR) no se restringen, como en POS Pricelist Channel.

## Preguntas frecuentes

**Falta una lista en la comparación de una línea.**
Tiene **Solo vender sus productos** y ninguna regla vigente llega a ese producto. Agrega una regla para el producto, su categoría o una regla global, y recarga la caja.

**¿Importa la cantidad mínima de una regla?**
No. Una regla llega a un producto sea cual sea su cantidad mínima, como en POS Pricelist Channel; el precio luego sigue la cantidad.

**¿Funciona sin conexión?**
Sí, con las listas ya cargadas en la caja. El servidor vuelve a validar cuando llega la orden.

**¿Funciona con Odoo Community?**
Sí. Necesita la aplicación Punto de venta.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Incluye tu versión y edición de Odoo y, si puedes, una captura de pantalla. Personalizaciones a pedido.
