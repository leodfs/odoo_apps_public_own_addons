---
title: Cobranzas de crédito en el ticket de sesión
subtitle: Cada factura cobrada en la caja, con el cliente, el método de pago y el importe, impresa en el ticket de sesión.
edition: Enterprise
---

## Introducción

> **Requiere Odoo Enterprise.** Depende de *POS Partner Credit Line - Settle Due*, que completa *Point of Sale Settle Due* (`pos_settle_due`), un módulo que solo existe en Odoo Enterprise.

*POS Partner Credit Line - Settle Due* lista las facturas cobradas en la caja en la ventana de cierre y en el reporte de ventas. *POS Session Report Ticket* imprime un ticket de 76 mm de la sesión. Este módulo une los dos: el ticket recibe una sección **COBRANZAS DE CRÉDITO** con cada factura cobrada.

Es gratuito y se instala solo cuando los dos módulos están instalados, siempre que esté entre tus módulos: descárgalo también. No hay nada que configurar.

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta, Facturación (o Contabilidad) |
| Módulos requeridos | POS Partner Credit Line - Settle Due, POS Session Report Ticket |
| Idiomas | Inglés, español |

Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh) y reinicia el servidor: Odoo Apps no lo descarga con los dos módulos, así que descárgalo junto con ellos; ya entre tus módulos, se instala solo con ellos. Si ya estaban instalados antes de que llegara, actívalo a mano: en <span class="menu">Aplicaciones</span> haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Partner Credit Line - Session Report Ticket</strong> y haz clic en <span class="menu">Activar</span>.

## El ticket

**Ticket de reporte de sesión** en el menú de la caja, **Cerrar caja/Imprimir corte**, o el botón **Ticket de reporte de sesión** de la sesión en el backend: después del corte de caja, la sección muestra por cada factura cobrada el documento y el cliente, los métodos de pago y el importe, y el total.

![La sección COBRANZAS DE CRÉDITO del ticket de sesión](images/es/01_session_ticket.png)

| Línea | Qué muestra |
|---|---|
| Documento · cliente | La factura cobrada y su cliente, en mayúsculas como el resto del ticket. |
| Método de pago e importe | Una línea por método de pago, con lo cobrado con él para ese comprobante (una nota de crédito aplicada sale como *Notas de crédito*). |
| TOTAL | La suma de las cobranzas de la sesión. |

Una factura pagada en dos pedidos de la misma sesión aparece dos veces, una por pedido. Los pedidos cancelados no se cuentan. Sin cobranzas, la sección no se imprime.

## Preguntas frecuentes

**¿Tengo que instalarlo?**
No: Odoo lo instala cuando están instalados *POS Partner Credit Line - Settle Due* y *POS Session Report Ticket*.

**¿El total es el mismo que el de la ventana de cierre?**
Sí: los dos leen los mismos pedidos de la sesión.
