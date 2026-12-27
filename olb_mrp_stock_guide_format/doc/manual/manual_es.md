---
title: MRP Stock Guide Format
subtitle: Los componentes de cada kit agrupados bajo el kit en la guía de remisión impresa, como en el recibo de entrega de Odoo. Gratuito: descárguelo con Stock Guide Format y se instala solo cuando está Manufactura.
edition: Community y Enterprise · Gratuito
---

## Descripción general

Un kit (una lista de materiales de tipo *Kit* en **Manufactura**) se entrega como sus componentes: una venta de 12 cajas de regalo mueve 12 bolsas de café en grano y 24 de café molido. El recibo de entrega de Odoo agrupa esos componentes bajo el nombre del kit; la guía de remisión de **Stock Guide Format** los listaba uno por uno, mezclados con los demás productos. Este pequeño módulo gratuito lleva las secciones de kit a la guía.

!!! note "Datos de ejemplo"
    Todos los datos de este manual son ficticios: la empresa (Empresa Demo S.A.C.), sus clientes, proveedores, personas, placas y números de documento.

### Qué incluye

| Función | Qué hace |
|---|---|
| Secciones de kit | En la guía impresa, los componentes de cada kit van después de una línea con el nombre del kit, con sus cantidades (y su lote o número de serie cuando la guía los imprime). |
| Otros productos | Los productos que no son parte de un kit van bajo *Productos no asociados con un kit*. |
| Paquetes | Cuando la transferencia usa paquetes, los componentes empacados en una caja quedan en la sección de su caja; solo los kits que quedaron fuera de las cajas tienen su sección de kit. Cada componente se imprime una sola vez. |
| Se instala solo | Descárguelo con Stock Guide Format (Odoo Apps no lo agrega): Odoo lo instala cuando Manufactura y Stock Guide Format están instalados; no hay nada que configurar. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Aplicaciones de Odoo | Inventario y Manufactura |
| Módulos propios que necesita | Stock Guide Format |
| Precio | Gratuito |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

<ol class="steps">
<li>Descárguelo junto con los módulos que une: Odoo Apps no lo descarga con ellos. Copie su carpeta en su ruta de addons personalizados (o agréguela a su repositorio de Odoo.sh), junto a los módulos que une, y reinicie el servidor de Odoo.</li>
<li>Vaya a <span class="menu">Aplicaciones</span> y haga clic en <span class="menu">Actualizar lista de aplicaciones</span>. No hay nada que activar: Odoo lo instala solo en cuanto están instalados los módulos que une. Si ya lo estaban, busque <strong>MRP Stock Guide Format</strong> y haga clic en <span class="menu">Activar</span>.</li>
</ol>

## Uso

En este módulo no hay nada que configurar. El kit viene de Manufactura: una lista de materiales con **Tipo de lista de materiales** *Kit*.

![La lista de materiales de la Caja de regalo de café, de tipo Kit, con sus dos componentes](images/es/01_kit_bom.png)

Venda o entregue el kit como siempre e imprima la guía de la transferencia (**Imprimir › Guías de remisión**). Los componentes salen agrupados bajo el kit:

![Los productos de la guía: la sección Caja de regalo de café con sus componentes y luego los productos no asociados con un kit](images/es/02_guide_kits.png)

**Ejemplo.** COMERCIAL LAGO AZUL S.A.C. compra 12 *Cajas de regalo de café* (cada una con una bolsa de café tostado en grano y dos de café molido) y 20 bolsas de cacao en polvo. La guía T001-00000052 imprime una línea *Caja de regalo de café* con 12 bolsas de café en grano y 24 de café molido debajo, y luego *Productos no asociados con un kit* con las 20 bolsas de cacao.

### Con paquetes

Cuando la entrega pone productos en paquetes, la guía imprime una sección por paquete, como siempre hace Stock Guide Format. Los componentes de un kit que entraron en una caja se imprimen en esa caja, con el nombre del kit junto a cada uno; los productos sueltos van bajo *Productos sin paquete asignado*.

![Una entrega con las cajas de regalo empacadas en una caja: la sección de la caja con los componentes y luego el café molido fuera de ella](images/es/03_guide_box.png)

**Ejemplo.** TEXTILES ANDINOS S.A.C. recibe 8 cajas de regalo empacadas en la caja CAJA-001 y 10 bolsas sueltas de café molido. La guía T001-00000053 imprime las 8 bolsas de café en grano y las 16 de café molido en la caja, y las 10 bolsas sueltas bajo *Productos sin paquete asignado*: 26 bolsas de café molido en total, cada una impresa una sola vez.

## A tener en cuenta

- Solo las listas de materiales de tipo *Kit* forman una sección. Los productos fabricados con una orden de fabricación son productos normales en la guía.
- Las cantidades son las que la transferencia movió realmente, como el resto de la guía.
- Sin kits en la transferencia, la guía es exactamente la de Stock Guide Format.

## Soporte

Consultas, instalación, adaptaciones y traducciones: escriba a **{{support}}**, {{author}}. Indíquenos su versión de Odoo y, si es un problema, envíe una captura de pantalla con el mensaje completo.
