---
title: Reimpresión de cobros de deuda
subtitle: Los cobros de cuenta de cliente y los depósitos sin líneas que vienen de Odoo 18.0 vuelven a la lista de órdenes del punto de venta, con su recibo para imprimir otra vez.
edition: Enterprise
---

## Resumen

Con el módulo `pos_settle_due` de Odoo Enterprise (cobro de cuentas de cliente en el TPV), el cliente que compró a cuenta paga su deuda en la caja, o deja un depósito a su favor.

- **En Odoo 19.0** ese cobro se registra con una línea, y la lista de órdenes del TPV lo muestra y lo reimprime de forma nativa. Para los cobros nuevos, este módulo no cambia nada.
- **En Odoo 18.0** el mismo cobro se registraba como una orden **sin líneas de producto**, solo con sus pagos. Después de migrar a 19.0, esas órdenes no aparecen en **Órdenes** con el filtro **Pagado** (Odoo fecha cada orden de la lista por su última línea) y, si se seleccionan, la pantalla muestra el aviso «Seleccione una orden o escanee un código QR» en lugar de la orden, sin el botón para imprimir el recibo.

Este módulo, gratuito, sirve para esas órdenes heredadas de 18.0: las vuelve a listar y, al seleccionarlas, muestra el cliente, la referencia y el importe, con los botones **Detalles** e **Imprimir recibo** de cualquier orden pagada. Además, en la lista muestra su referencia en lugar de «false», porque no tienen número de seguimiento.

### Qué incluye

| Función | Qué hace |
|---|---|
| En la lista de órdenes | Las órdenes pagadas sin líneas de sesiones anteriores vuelven a aparecer en **Órdenes**, filtro **Pagado**, y se buscan por referencia o cliente. |
| La orden, no el aviso | Seleccionada, una orden pagada sin líneas muestra su cliente, su referencia y su importe. |
| Imprimir recibo y Detalles | Los mismos botones que cualquier orden pagada: reimprimir el recibo o abrir la orden con sus pagos. |
| Nombre de la orden | Una orden sin número de seguimiento muestra su referencia en lugar de «false». |
| Solo órdenes pagadas | Una orden en curso sin líneas sigue mostrando el aviso nativo. |

### Para quién es

Empresas que usaban la venta a cuenta de cliente de Odoo Enterprise en 18.0, migraron a 19.0 y quieren seguir encontrando y reimprimiendo los cobros y depósitos de entonces.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | **Solo Enterprise** (on premise u Odoo.sh): necesita el módulo `pos_settle_due` de Odoo Enterprise |
| Aplicaciones | Punto de venta, con la forma de pago **Cuenta de cliente** |
| Módulo requerido | `pos_settle_due` (Odoo Enterprise), que se instala con él |
| Idiomas | Inglés y español. Otros idiomas a pedido. |

### Instalación

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o en tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Settle Due Reprint</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

No tiene ajustes: funciona en todos los puntos de venta en cuanto se instala. Vuelve a cargar los puntos de venta abiertos.

## En el TPV, paso a paso

<ol class="steps">
<li>En la barra superior del TPV, abre <strong>Órdenes</strong>.</li>
<li>En el filtro, elige <strong>Pagado</strong>. Escribe la referencia o el cliente en <em>Buscar órdenes...</em> si hace falta.</li>
<li>Haz clic en la orden del cobro: aparece el panel con el cliente, la referencia y el importe.</li>
<li>Haz clic en <strong>Imprimir recibo</strong> para reimprimir el recibo, o en <strong>Detalles</strong> para ver la orden con sus pagos.</li>
</ol>

![Un cobro de Deportes Cordillera hecho en 18.0, en la lista de órdenes pagadas](images/es/01_order_list.png)

![El panel del cobro con Detalles e Imprimir recibo](images/es/02_panel.png)

![Detalles: la orden con sus dos pagos, el importe en Tarjeta y el mismo importe en negativo en Cuenta de cliente](images/es/03_details.png)

Una orden de cobro de 18.0 tiene dos pagos: el importe en la forma de pago con la que pagó el cliente y el mismo importe, en negativo, en **Cuenta de cliente**. El recibo es el recibo normal de Odoo para esa orden, con sus pagos, en la impresora del punto de venta o en el navegador.

## Limitaciones

- Solo sirve para órdenes pagadas sin líneas, que en la práctica son los cobros y depósitos registrados en 18.0. Los cobros hechos en 19.0 ya tienen una línea y Odoo los muestra sin este módulo.
- Solo cambia la lista de órdenes del TPV: el backend ya muestra estas órdenes en <span class="menu">Punto de venta › Órdenes</span>.
- El módulo no crea cobros ni cambia cómo Odoo Enterprise los registra.

## Ejemplo

En la *Tienda Norte* de *Cumbre Outdoor S.A.*, Deportes Cordillera pagó con tarjeta, en 18.0, su deuda de $136,85: la orden *Orden 00041-002-0007* quedó sin líneas. Ya en 19.0 el cliente pide el comprobante: Martín Salazar abre **Órdenes**, filtro **Pagado**, encuentra la orden, la selecciona y hace clic en **Imprimir recibo**.

## Preguntas frecuentes

**¿Lo necesito si empecé directamente en 19.0?**
No. En 19.0 los cobros se crean con una línea y Odoo los lista y reimprime de forma nativa.

**¿Funciona con Odoo Community?**
No. Los cobros de deuda en el TPV son de Odoo Enterprise (`pos_settle_due`), que este módulo necesita.

**¿Hay que configurar algo?**
No. Basta con instalarlo y volver a cargar el punto de venta.

## Soporte

Para dudas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, una captura de pantalla. Personalizaciones a pedido.
