---
title: Total de artículos
subtitle: Cuántos artículos está pagando el cliente, en la orden y en el recibo.
edition: Community y Enterprise
---

## Introducción

Cuando una orden tiene varios productos, y varias unidades de algunos, el cajero tiene que sumarlos para revisar la bolsa, y el cliente suele preguntar cuántos artículos está pagando. Odoo muestra las líneas y el importe de la orden, no el número de artículos.

Este módulo muestra el número de artículos en la orden del punto de venta y en el recibo. No hay nada que configurar: una vez instalado, el total está en todos los puntos de venta de la base de datos.

### Qué incluye

| Función | Qué hace |
|---|---|
| Artículos en la orden | *Total de artículos en el carrito*, la última fila del resumen de la orden, debajo de *Total*, actualizada al agregar o quitar productos. |
| Artículos en el recibo | El mismo total en el recibo, como *Total de artículos:*, debajo del total y los pagos: en papel, en pantalla y en el recibo enviado por correo. |
| Unidades, no líneas | Se suman las cantidades: tres pares de medias son tres artículos. |
| Combos | Un combo cuenta como un artículo, contenga los productos que contenga. |
| Productos devueltos | Una línea con cantidad negativa no se cuenta. |
| Sin conexión | El total se calcula en la caja: no necesita conexión. |

### Para quién es

Tiendas que embolsan la orden en la caja, y cualquier negocio que quiera el número de artículos a la vista del cajero y en el recibo.

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 18.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons personalizados (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Items Count</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

No hay nada que configurar: el módulo no agrega ajustes, campos, menús, grupos de acceso ni acciones programadas. Una caja abierta muestra el total cuando se recarga después de la instalación. Para dejar de mostrarlo, desinstala el módulo.

## En la caja

La orden muestra **Total de artículos en el carrito** como última fila de su resumen, debajo de *Impuestos* y *Total*. Cambia en cuanto se agrega un producto, se cambia una cantidad o se quita una línea.

![La orden cuenta 7 artículos: 2 botellas de agua, una mochila, 3 pares de medias y un kit de camping](images/es/01_cart.png)

En el ejemplo la orden tiene 2 Botella de agua 1L, una Mochila Trail 30L, 3 Medias de trekking y un Kit de camping, un combo con una Linterna de camping y una Bolsa de dormir: 2 + 1 + 3 + 1 = 7 artículos, por $ 367,20. El kit cuenta una vez; los dos productos que contiene no se vuelven a contar.

### Cómo se cuentan los artículos

| Línea de la orden | Qué suma |
|---|---|
| Un producto con cantidad 3 | 3 |
| Un combo (la línea del combo) | Su cantidad: 1 por un kit |
| Los productos dentro de un combo | Nada: son parte del combo |
| Un producto vendido por peso, 0,75 kg | 0,75 |
| Una línea con cantidad negativa (un producto devuelto) | Nada |

El total se muestra como un número simple, con punto decimal: *7* para unidades enteras, *7.75* cuando hay en la orden un producto vendido por peso.

### Productos devueltos

Una línea con cantidad negativa, hecha con la tecla <span class="menu">+/-</span> del teclado numérico o por un reembolso, no es un artículo vendido y no se cuenta. En el ejemplo se venden 2 Medias de trekking y se devuelve 1 Botella de agua 1L ($ 11,61 en total): la orden cuenta 2 artículos. Una orden de reembolso, donde todas las líneas son negativas, muestra 0 artículos.

![Una orden con 2 pares de medias vendidos y una botella de agua devuelta cuenta 2 artículos](images/es/03_return.png)

## En el recibo

El recibo muestra el mismo total, **Total de artículos:**, debajo del total y los pagos, para que el cliente también pueda revisarlo. Está en el recibo impreso, en la pantalla del recibo, en un recibo impreso de nuevo desde <span class="menu">Órdenes</span> y en la imagen del recibo enviada por correo.

![El recibo de la orden cuenta los mismos 7 artículos, debajo de los pagos](images/es/02_receipt.png)

## Qué se guarda

El total no se guarda: se calcula a partir de las líneas de la orden cada vez que se muestra la orden o el recibo. La orden conserva sus líneas y cantidades como siempre, así que el backend, los reportes y las facturas no cambian. Como la caja lo calcula sola, el total también se ve cuando la caja no tiene conexión.

## Preguntas frecuentes

**¿Cuenta líneas o unidades?**
Unidades. Una línea con 3 unidades suma 3.

**¿Hay que configurar algo?**
No. El total aparece en todos los puntos de venta de la base de datos en cuanto se instala el módulo.

**¿Se puede mostrar en un solo punto de venta?**
No. Aparece en todos.

**¿Por qué un reembolso muestra 0 artículos?**
Un reembolso tiene cantidades negativas: los productos devueltos no son artículos vendidos.

**¿El total se guarda con la orden?**
No. Se calcula a partir de las líneas en la pantalla y en el recibo.

**¿Funciona con Odoo Community?**
Sí. Solo necesita la aplicación Punto de venta.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
