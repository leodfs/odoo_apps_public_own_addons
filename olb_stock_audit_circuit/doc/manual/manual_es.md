---
title: Stock Audit Circuit
subtitle: La base del lado de existencias de la auditoría de cierre: el método de inventario de cada empresa y sus circuitos de existencias (las compras frente a la variación de existencias), medidos uno por uno, explicados por causa y llevados hasta sus documentos.
edition: Community y Enterprise
---

## Introducción

En un plan de cuentas que registra las compras y la variación de existencias en cuentas separadas, cada compra de mercadería se escribe dos veces: una como lo que se compró (*Compras*) y otra como el cambio que produjo en las existencias (*Variación de existencias*, contra la cuenta de existencias). Cuando todo lo que entró tiene su factura, y todo lo facturado entró, las dos partes suman cero. Lo que queda al cierre es la pregunta que el contador tiene que responder: una factura que todavía falta, mercadería facturada y no recibida, un conteo registrado en la cuenta equivocada, un flete que nunca se capitalizó, un asiento digitado a mano.

La cifra por sí sola no explica nada. Este módulo la convierte en una lista de causas, circuito por circuito, cada una con el chequeo que la corrige, y la lleva hasta los documentos: las líneas de compra recibidas y no facturadas y facturadas y no recibidas, los asientos de almacén que tocaron una cuenta de compras y los asientos manuales. Para las dos primeras prepara el ajuste de cierre; para la tercera, la reclasificación. Además le pregunta a cada empresa, una sola vez, si lleva un inventario permanente o periódico, para que ningún chequeo levante el total de las compras como diferencia donde eso es lo normal.

Es la base gratuita de los chequeos de existencias de la auditoría de cierre (Account Audit Engine). Los chequeos de inventario (ST-02 y ST-03) vienen con **Stock Audit Inventory**, que se vende aparte, se instala solo sobre este módulo y tiene su propio manual.

### Qué incluye

| Función | Qué hace |
|---|---|
| Método de inventario | Permanente o periódico, empresa por empresa, en el bloque **Auditoría de cierre** de los ajustes. Una empresa periódica informa los chequeos del circuito como *No aplica* en lugar de levantar sus compras. |
| Circuitos de existencias | Las cuentas de compras, variación de existencias, costos vinculados con las compras y existencias que van juntas, declaradas una vez por empresa mediante roles de cuenta. Una sucursal usa los circuitos de su empresa matriz. |
| ST-01 Residuo del circuito de existencias | Lo comprado frente al cambio que produjo en las existencias, circuito por circuito, a la fecha de cierre, explicado al céntimo por causa. Crítico; mueve la diferencia abierta de la corrida. |
| ST-10 Documentos del circuito de existencias | El residuo llevado hasta sus documentos: líneas de compra recibidas y no facturadas, facturadas y no recibidas, asientos de almacén registrados en las compras y asientos manuales. No mueve la diferencia abierta. |
| Ajustes de cierre | Para las líneas de compra, un asiento en borrador con fecha de cierre y su reversión el primer día del mes siguiente. |
| Reclasificación | Para los asientos de almacén registrados en las compras, un asiento en borrador que los lleva a la variación de existencias, sin reversión. |
| Cuándo no aplica | Las empresas con la valoración automatizada de Odoo y sin circuito, las empresas periódicas y las que nunca movieron existencias reciben *No aplica* con el motivo; una pregunta sin responder recibe *No se pudo evaluar*. |

### Para quién es

Contadores que cierran el mes con un plan de cuentas que lleva las compras y la variación de existencias por separado (un plan de estilo peruano, o cualquier plan con un par 60/61) y tienen que explicar lo que queda entre ellas; controllers que revisan el cierre; y, mediante el desglose de cada hallazgo, los equipos de compras y de almacén que corrigen los documentos.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 18.0 |
| Edición | Community y Enterprise (en servidor propio u Odoo.sh) |
| Aplicaciones de Odoo | Inventario con valoración de inventario (`stock_account`) |
| Módulos propios que necesita | Account Audit Engine |
| Se instala solo con | Account Audit Engine y la valoración de inventario |
| Se complementa con | Stock Audit Inventory (chequeos de inventario), Purchase Audit Checks (PU-01, PU-02), MRP Audit Checks |
| Precio | Gratis |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

### Instalación

Odoo Apps no lo descarga con los módulos que necesita: descárguelo junto con ellos (es gratuito). Una vez entre sus módulos, Odoo lo instala solo en cuanto está instalado el último de Account Audit Engine y la valoración de inventario.

<ol class="steps">
<li>Copie la carpeta del módulo en su ruta de addons personalizados (o agréguela a su repositorio de Odoo.sh), junto a los módulos que necesita, y reinicie el servidor de Odoo.</li>
<li>Si esos módulos ya estaban instalados antes de que llegara la carpeta, vaya a <span class="menu">Aplicaciones</span>, haga clic en <span class="menu">Actualizar lista de aplicaciones</span>, busque <strong>Stock Audit Circuit</strong> y haga clic en <span class="menu">Activar</span> una vez.</li>
</ol>

La instalación agrega los chequeos ST-01 y ST-10 a la rama **Almacenes** de la auditoría, la referencia *IAS2-11*, dos roles de cuenta (**Existencias por recibir** y **Facturas por recibir**), el menú **Circuitos de existencias** y dos ajustes. No crea ningún circuito ni cambia ningún dato: mientras cada empresa no responda el método de inventario, los chequeos del circuito informan *No se pudo evaluar*.

### Permisos

| Grupo | Circuitos | Ajustes |
|---|---|---|
| Auditor (auditoría de cierre) | Los lee | — |
| Administrador de contabilidad | Los crea, cambia y elimina | Método de inventario |
| Administrador de inventario | Los crea, cambia y elimina | — |

Cada usuario ve los circuitos de las empresas a las que tiene acceso. La corrida lee los circuitos de la empresa matriz de una sucursal aunque el auditor no tenga acceso a ella.

## Configuración

Todo lo configura un administrador contable, empresa por empresa, en tres lugares: los ajustes, los roles de cuenta y los circuitos.

### 1. El método de inventario

<span class="menu">Contabilidad › Configuración › Ajustes</span>, bloque **Auditoría de cierre**.

![El bloque Auditoría de cierre de los ajustes de Cumbre Outdoor S.A.: Auditar esta empresa marcado, Método de inventario en permanente y el ajuste Circuitos de existencias con su enlace Declarar los circuitos (estos dos resaltados), y Roles de cuenta con Asignar los roles y Llenar automáticamente.](images/es/01_settings.png)

| Campo | Qué decide | Valor recomendado |
|---|---|---|
| Método de inventario | **Permanente: cada compra mueve la existencia** — Odoo valoriza la mercadería a medida que se mueve y corren los chequeos del circuito. **Periódico: la existencia solo se cuenta al cierre** — lo comprado va al gasto, así que los chequeos del circuito informan *No aplica*. Vacío: los chequeos del circuito informan *No se pudo evaluar*. | Permanente en una empresa con valoración automatizada; periódico solo si las existencias se ajustan con un conteo al cierre. |
| Circuitos de existencias | **Declarar los circuitos** abre la lista de circuitos. Solo se muestra cuando el método es permanente. | — |

**Auditar esta empresa** y **Roles de cuenta** (con *Asignar los roles* y *Llenar automáticamente*), que se ven en el mismo bloque, pertenecen al motor.

### 2. Los roles de cuenta del circuito

Un circuito no nombra cuentas: nombra **roles de cuenta**, que cada empresa asigna a sus cuentas. Así una misma definición sirve para varias empresas y planes de cuentas.

<ol class="steps">
<li>En <span class="menu">Contabilidad › Revisión › Auditoría de cierre › Configuración › Roles de cuenta</span>, cree los roles del circuito, por ejemplo <em>Compras de mercadería</em>, <em>Variación de mercadería</em>, <em>Fletes y aduanas de mercadería</em> y <em>Mercadería en existencia</em> (el catálogo de roles es para los administradores contables).</li>
<li>En <span class="menu">Configuración › Funciones de cuenta por empresa</span>, asigne cada rol a las cuentas de la empresa.</li>
<li>Asigne también los dos roles que trae el módulo: <strong>Existencias por recibir</strong> (una cuenta de activo para la mercadería facturada y no recibida) y <strong>Facturas por recibir</strong> (una cuenta por pagar para la mercadería recibida y no facturada). Sin ellos, el ST-10 explica las líneas de compra pero no puede preparar su ajuste de cierre, y dice qué rol falta.</li>
</ol>

![Funciones de cuenta por empresa de Cumbre Outdoor Tiendas S.A.: los cuatro roles del circuito de mercadería (601100 Compras de mercadería, 611100 Variación de mercadería, 609100 Fletes de compras, 120100 Mercadería en existencia) y los dos roles de los ajustes de cierre (121100 Productos por recibir, 211100 Facturas por recibir), todos asignados A mano.](images/es/02_roles.png)

### 3. Los circuitos de existencias

<span class="menu">Auditoría de cierre › Configuración › Circuitos de existencias</span>, o **Declarar los circuitos** en los ajustes. La lista se agrupa por empresa y se puede reordenar arrastrando.

![La lista de circuitos de existencias, agrupada por empresa: Cumbre Outdoor Tiendas S.A. tiene un circuito, Mercadería, con Compras de mercadería, Variación de mercadería, Fletes y aduanas de mercadería y Mercadería en existencia.](images/es/03_circuits.png)

| Campo | Qué decide | Valor recomendado |
|---|---|---|
| Nombre | Cómo se nombra el circuito en los hallazgos (*Mercadería: …*). Único por empresa. | Lo que contiene el circuito: *Mercadería*, *Materias primas*, *Envases*. |
| Compras | El rol cuyas cuentas reciben lo comprado. Obligatorio. | Las cuentas de compras de ese tipo de bienes (60x). |
| Variación de existencias | El rol cuyas cuentas reciben el cambio que la compra produjo en las existencias. Obligatorio, y distinto de Compras. | Las cuentas de variación de existencias (61x). |
| Costos vinculados con las compras | Flete, aduana y agencia que forman parte del costo de la mercadería. Son parte del circuito: lo que no se capitalizó queda en el residuo. | Las cuentas de costos vinculados (609x), si las usa. |
| Existencias | Las cuentas de balance donde termina la mercadería. No forman parte del residuo; se muestran para que el hallazgo se pueda leer frente al balance. | Las cuentas de existencias (20x). |
| Empresa | La empresa del circuito. Una sucursal usa los circuitos de su empresa matriz y se mide con sus propios asientos. | — |
| Secuencia | Orden de los circuitos en la lista y en los hallazgos. | — |
| Nota | Texto libre debajo del circuito. | Por qué existe el circuito, quién lo lleva. |
| Activo | Los circuitos archivados no se miden. | — |

![El circuito Mercadería de Cumbre Outdoor Tiendas S.A.: Compras de mercadería, Variación de mercadería, Fletes y aduanas de mercadería y Mercadería en existencia, secuencia 10, con su nota «Un solo circuito: las tiendas solo revenden. El flete de las compras lo factura el transportista.»](images/es/04_circuit_form.png)

Una tienda tiene un circuito; una empresa que fabrica tiene uno para materias primas, otro para suministros y otro para envases. Sumarlos da una cifra sin sentido contable, así que cada uno se mide por separado y levanta su propio hallazgo.

!!! note "La valoración estándar de Odoo no necesita circuitos"
    Con la valoración automatizada de Odoo y un plan de cuentas sin el par compras / variación de existencias, las recepciones y las facturas pasan por las cuentas transitorias de existencias y no hay ningún par que conciliar. Entonces el ST-01 y el ST-10 informan *No aplica* y dicen por qué; el PU-01 y el PU-02 (Purchase Audit Checks) cubren las recepciones y facturas pendientes. Declare circuitos solo donde su plan registre las compras y la variación de existencias por separado.

### Errores que puede mostrar la configuración

| Mensaje | Por qué | Cómo corregirlo |
|---|---|---|
| *Una empresa no puede declarar el mismo circuito dos veces.* | Dos circuitos de la misma empresa con el mismo nombre. | Cambie el nombre de uno o archívelo. |
| *La compra y la variación de existencias no pueden ser el mismo rol: el residuo sería siempre cero.* | Compras y Variación de existencias apuntan al mismo rol. | Elija dos roles distintos. |

## Uso paso a paso

Los chequeos corren con cada corrida de auditoría, igual que los chequeos del libro mayor; el manual del motor explica en general las corridas, los hallazgos y sus acciones. Esta sección muestra lo propio del ST-01 y del ST-10.

### Ejecutar la auditoría

<ol class="steps">
<li>Abra <span class="menu">Contabilidad › Revisión › Auditoría de cierre › Corridas de auditoría</span> y cree una corrida para la empresa y el periodo (o abra la corrida del mes).</li>
<li>Haga clic en <strong>Ejecutar</strong>. La pestaña <strong>Cobertura</strong> recibe una fila por chequeo: el ST-01 y el ST-10 quedan en <em>Con hallazgos</em>, <em>Limpio</em>, <em>No aplica</em> o <em>No se pudo evaluar</em>, con el motivo.</li>
<li>Abra <strong>Hallazgos abiertos</strong> y trabaje primero el ST-01: su desglose dice qué causa pesa más. Luego el ST-10, que muestra el mismo residuo documento por documento.</li>
</ol>

![La corrida 2026-12-01 / 2026-12-13 de Cumbre Outdoor Tiendas S.A., en estado Hecha: diferencia abierta de $ -1.210,00 (ST-01 y ST-03), 8 hallazgos abiertos, 1 hallazgo crítico y el siguiente paso del cierre.](images/es/06_run.png)

![La cobertura de esa corrida: ST-01 Residuo del circuito de existencias Con hallazgos por $ -1.066,00 (1 hallazgo), ST-10 Documentos del circuito de existencias $ -1.156,00 (4 hallazgos); los chequeos de inventario de la misma empresa están en Limpio salvo el ST-03 ($ -144,00).](images/es/07_coverage_circuit.png)

### ST-01 Residuo del circuito de existencias

Para cada circuito, el saldo a la fecha de cierre de sus cuentas de compras, variación de existencias y costos vinculados, separado por causa. En Odoo 18 la recepción y la factura registran cada una su asiento en su propia fecha, así que una recepción sin su factura, o una factura sin su recepción, queda en el residuo hasta que llega el otro documento. El residuo es la suma de las tres partes; cada línea del desglose es una causa, con la cuenta que tocó y su importe, de la mayor a la menor:

| Causa | Qué significa | Se corrige en |
|---|---|---|
| Recepciones con orden de compra frente a sus facturas: precio, tipo de cambio o cantidad | Una recepción y su factura difieren, o falta una de las dos. También pertenece aquí la diferencia de precio que Odoo registra cuando llega la factura. | PU-01, PU-02 |
| Recepciones de proveedor sin orden de compra | Ninguna factura las va a cruzar. | La recepción |
| Líneas de factura que no son mercadería: descuentos, servicios | Descuentos, rebajas y servicios facturados en una cuenta de compras. | C3: la cuenta de la línea de factura |
| Costos vinculados sin capitalizar | Flete, aduana o agencia que siguen en las cuentas de costos vinculados. | A5: capitalizarlos (costos en destino) |
| Costos en destino fuera de los costos vinculados | Costos en destino registrados fuera del rol de costos vinculados. | A3 |
| Resultados del conteo registrados en la variación de existencias | Ajustes de inventario cuya contrapartida es una cuenta del circuito. | ST-03 |
| Devoluciones y entregas a clientes | Movimientos de existencias hacia o desde clientes que tocaron el circuito. | La cuenta de la categoría |
| Movimientos por ubicaciones de inventario, producción o tránsito | Otros movimientos de existencias que tocaron el circuito. | La cuenta de la ubicación |
| Valor reescrito a mano | Una revalorización de las existencias (un nuevo costo o valor digitado a mano) cuyo asiento tocó el circuito. | Confirme la revalorización |
| Reclasificaciones de los asientos de almacén que tocaron las compras, preparadas por la auditoría (ST-10) | La reclasificación del ST-10, una vez contabilizada. | — |
| Asientos manuales | Asientos varios sin factura ni movimiento de existencias. | Decide Contabilidad |
| Otros asientos | Todo lo demás. | — |

No se miden los asientos de cierre de Contabilidad que se revierten el primer día del mes siguiente, ni los ajustes de cierre de la propia auditoría. Se respetan los diarios excluidos del chequeo. Cuando la variación de existencias apenas se mueve frente a las compras (menos de una décima parte), el hallazgo lo dice: probablemente el circuito no se lleva y la cifra no es un defecto.

El texto del hallazgo termina con la **conciliación por documento**: el residuo es igual a los asientos de almacén en las compras, más las líneas de compra recibidas y no facturadas y facturadas y no recibidas, más los asientos manuales y las demás causas, y *sin explicar* debe dar $ 0,00.

![El ST-01 del circuito Mercadería: $ -326,00 de compras contra $ -980,00 de variación de existencias dejan $ -1.066,00 al 13/12/2026, explicado por 5 causas; veredicto Corregir la operación, y ¿Qué pasó? muestra la conciliación por documento con $ 0,00 sin explicar.](images/es/08_residue.png)

![La cifra y el desglose de ese hallazgo: importe $ -1.066,00, base $ 326,00, severidad Crítico; Recepciones con orden de compra frente a sus facturas $ -980,00 en 611100 Variación de mercadería (5 asientos), Asientos manuales $ -320,00 en 601100 Compras de mercadería, Costos vinculados sin capitalizar $ 240,00 en 609100 Fletes de compras, Líneas de factura que no son mercadería $ -150,00 y Resultados del conteo $ 144,00 en 601100 Compras de mercadería; total $ -1.066,00.](images/es/09_residue_breakdown.png)

El veredicto es **Corregir la operación**: cada causa tiene su propia corrección, y un solo asiento contra el residuo las escondería. El residuo se mueve solo a medida que se corrige cada una.

### ST-10 Documentos del circuito de existencias

El mismo residuo, documento por documento, en hasta cuatro hallazgos por circuito. Sus hallazgos no mueven la diferencia abierta de la corrida: explican la del ST-01.

![Los cuatro hallazgos ST-10 de Cumbre Outdoor Tiendas S.A.: facturado y no recibido $ 1.500,00 (Abierto), asientos de almacén en las compras $ 144,00 (Corregido), un asiento manual $ -320,00 (Abierto) y recibido y no facturado $ -2.480,00 (En revisión); total $ -1.156,00.](images/es/10_documents.png)

| Hallazgo | Qué lista | Veredicto | Qué prepara la auditoría |
|---|---|---|---|
| Recibido y no facturado | Líneas de compra con más recibido que facturado a la fecha de cierre: orden, proveedor, producto, fecha del pedido, cantidades recibida y facturada, valor. | Ajuste de cierre | Débito compras / crédito **Facturas por recibir** (por proveedor): la recepción ya registró las existencias contra la variación de existencias. Se revierte el día 1. |
| Facturado y no recibido | Líneas de compra con más facturado que recibido. | Ajuste de cierre | Débito **Existencias por recibir** / crédito variación de existencias: la factura ya registró la compra. Se revierte el día 1. |
| Asientos de almacén en las compras | Asientos de valoración de recepciones, entregas, devoluciones, conteos o ajustes de valor que fueron a una cuenta de compras, agrupados por categoría de producto y por la cuenta de la categoría que los envió allí. | Corresponde asiento | Reclasificación: crédito a las cuentas de compras, débito a la variación de existencias. Sin reversión. |
| Asientos manuales | Asientos varios en las compras o en la variación de existencias sin factura ni movimiento de existencias. | Decide Contabilidad | Nada: reclasifique cada uno o conserve su sustento. |

Solo se leen las líneas de compra cuyos productos registran sus recepciones (cuenta de entrada de existencias) en una cuenta del circuito. Una línea de triangulación (dropship) se lee como una recepción: espera su factura igual que ella.

#### Presentar las líneas de compra al cierre

<ol class="steps">
<li>Abra el hallazgo <em>recibida y no facturada</em>. <strong>¿Qué hago?</strong> indica registrar la factura de cada línea de compra y, al cierre, presentarla con el ajuste de cierre.</li>
<li>Haga clic en <strong>Presentar las compras recibidas y no facturadas (se revierte el día 1 del mes siguiente)</strong> en el hallazgo, o en <strong>Ajuste de cierre</strong> en su encabezado (para la mercadería facturada y no recibida el botón dice <em>Presentar lo facturado y no recibido como existencias por recibir</em>). Se abre el asistente del motor: revise la fecha de cierre, la fecha de reversión (primer día del mes siguiente), el diario y la vista previa de las líneas, y confirme.</li>
<li>Se crean dos asientos en borrador: el ajuste con la fecha de cierre y su reversión. El hallazgo pasa a <em>En revisión</em> y muestra un botón inteligente <strong>Ajuste de cierre</strong> que abre el asiento. Contabilidad contabiliza ambos; las corridas siguientes no los miden.</li>
</ol>

![El hallazgo ST-10 de las casacas recibidas y no facturadas, después de su ajuste de cierre: En revisión, veredicto Ajuste de cierre, el botón inteligente Ajuste de cierre arriba y las preguntas ¿Qué pasó?, ¿Por qué importa?, ¿Quién? (Compras) y ¿Qué hago?](images/es/11_unbilled.png)

![Su desglose: P00010, Mayorista Sendero LLC, Casaca impermeable, pedido el 13/12/2026: recibido 40, facturado 0, $ -2.480,00 en 120100 Mercadería en existencia.](images/es/12_unbilled_lines.png)

![El ajuste de cierre en borrador, Ajuste de cierre ST-10 2026-12 con fecha contable 13/12/2026: 601100 Compras de mercadería al débito $ 2.480,00 contra 211100 Facturas por recibir al crédito $ 2.480,00 para Mayorista Sendero LLC; el chatter nombra su reversión.](images/es/13_closing_entry.png)

#### Reclasificar los asientos de almacén registrados en las compras

<ol class="steps">
<li>Abra el hallazgo <em>asientos de almacén llevaron … a las compras</em>. Cada línea indica la categoría y por qué sus asientos terminaron allí, por ejemplo <em>601100 es la cuenta de gasto de la categoría</em> (o su cuenta de entrada de existencias, de salida de existencias o de diferencia de precio), o que la cuenta no es una de la categoría (viene del producto o de la ubicación).</li>
<li>Primero corrija la cuenta que nombra la línea, para que no se repita.</li>
<li>Haga clic en <strong>Preparar la reclasificación en borrador</strong> en el hallazgo (o en <strong>Generar por proceso</strong> en su encabezado). Acredita las cuentas de compras y debita la variación de existencias (la cuenta preferida del rol, o su única cuenta), en el diario de la auditoría o en el primer diario general, con la referencia <em>Reclasificación ST-10 &lt;circuito&gt;</em>. Un diálogo indica lo que se creó; el hallazgo queda <em>Corregido</em> y muestra un botón inteligente <strong>Asiento</strong>.</li>
</ol>

![El hallazgo ST-10 de los asientos de almacén en las compras: importe $ 144,00 en 601100 Compras de mercadería, resolución Asiento en borrador para revisión; su línea de desglose Mercadería, movimientos de almacén: 601100 es la cuenta de gasto de la categoría, $ 144,00.](images/es/14_stock_purchase.png)

![La reclasificación en borrador, Reclasificación ST-10 Mercadería: 601100 Compras de mercadería al crédito $ 144,00, 611100 Variación de mercadería al débito $ 144,00.](images/es/15_reclassification.png)

Reclasificar no cambia el residuo: pone cada importe en su cuenta. Una vez contabilizada, el ST-01 la muestra como la causa *Reclasificaciones de los asientos de almacén que tocaron las compras, preparadas por la auditoría (ST-10)*.

#### Asientos manuales

![El hallazgo ST-10 de los asientos manuales: MISC/2026/12/0001 (Bolsas y etiquetas tomadas de las compras) del 12/12/2026, $ -320,00 en 601100 Compras de mercadería.](images/es/16_manual.png)

La auditoría no prepara nada para ellos: Contabilidad decide asiento por asiento, y lo reclasifica o conserva su sustento y descarta el hallazgo con el motivo.

### Cuándo no aplican

| Situación | ST-01 / ST-10 |
|---|---|
| La empresa nunca valorizó ni movió existencias | *No aplica* (todos los chequeos de la rama Almacenes) |
| Inventario periódico | *No aplica* |
| Ningún circuito declarado y el plan no lo necesita | *No aplica*, con el motivo |
| Método de inventario sin declarar | *No se pudo evaluar* |
| Inventario permanente, se esperan circuitos y no hay ninguno declarado | *No se pudo evaluar* |
| Un circuito cuyo rol de compras o de variación de existencias no tiene cuenta asignada | La cobertura dice *El circuito … no tiene ninguna cuenta asignada para …*; *No se pudo evaluar* cuando ningún otro circuito levanta un hallazgo |

![La cobertura de Cumbre Outdoor S.A., que usa la valoración estándar de Odoo: ST-01 y ST-10 No aplica (no ha declarado ningún circuito de compras y su plan de cuentas no lo necesita), mientras que el ST-02 y el ST-03 levantan sus hallazgos.](images/es/05_coverage_standard.png)

## Casos prácticos

La demo tiene dos empresas. **Cumbre Outdoor S.A.** usa la valoración estándar de Odoo y no declara ningún circuito. **Cumbre Outdoor Tiendas S.A.** vende mercadería y lleva por separado las compras (601100), la variación de mercadería (611100), los fletes de compras (609100) y la mercadería en existencia (120100), con el circuito *Mercadería*. La corrida cubre del 01/12/2026 al 13/12/2026 y la hace la auditora Andrea Salinas.

**1. Una empresa que no necesita circuito.** Cumbre Outdoor S.A. registra sus recepciones y facturas a través de las cuentas transitorias de existencias. El ST-01 y el ST-10 informan *No aplica*: *Cumbre Outdoor S.A. no ha declarado ningún circuito de compras y su plan de cuentas no lo necesita: la valorización estándar de Odoo registra las compras directamente en las cuentas de existencias o de gastos, sin un par compras / variación de existencias que conciliar.* El motivo sigue y nombra los chequeos que leen las recepciones y facturas pendientes (PU-01 y PU-02).

**2. El residuo del circuito de mercadería.** En diciembre, Cumbre Outdoor Tiendas S.A.:

| Documento | Importe | Cuenta | Causa en el ST-01 |
|---|---|---|---|
| Recepciones SJS/IN/00001 y SJS/IN/00002 (STJ/2026/12/0001 a 0003) y facturas FACTU/2026/12/0001 y 0002 de las órdenes P00009, P00010 y P00011 | 980,00 | 611100 | Recepciones con orden de compra frente a sus facturas: $ -980,00, 5 asientos |
| MISC/2026/12/0001, bolsas y etiquetas tomadas de las compras | 320,00 | 639100 / 601100 | Asientos manuales: $ -320,00 |
| Fletes Cordillera LLC, factura RF-10611 | 240,00 | 609100 | Costos vinculados sin capitalizar: $ 240,00 |
| Mayorista Sendero LLC, nota de crédito TW-NC-0912 (rebaja) | 150,00 | 601100 | Líneas de factura que no son mercadería: $ -150,00 |
| Conteo STJ/2026/12/0004: faltan 3 Zapatillas de trail running a $ 48,00 | 144,00 | 120100 / 601100 | Resultados del conteo: $ 144,00 |

Las recepciones y las facturas de productos almacenables se registran ambas en 611100 (la cuenta de entrada de existencias de la categoría). Los $ -980,00 son las casacas recibidas y no facturadas ($ -2.480,00) más las medias facturadas y no recibidas ($ 1.500,00); P00009 (60 zapatillas y 300 medias) se recibió y facturó por el mismo valor y se anula. Compras $ -326,00 (144,00 − 150,00 − 320,00) más variación de existencias $ -980,00 más costos vinculados $ 240,00 dejan **$ -1.066,00**. La conciliación por documento da la misma cifra: $ 144,00 de asientos de almacén en las compras − $ 2.480,00 de recibido y no facturado + $ 1.500,00 de facturado y no recibido − $ 320,00 de asientos manuales + $ 240,00 de costos vinculados − $ 150,00 de líneas de factura que no son mercadería; sin explicar: $ 0,00.

**3. Mercadería recibida y no facturada.** Orden P00010: 40 Casacas impermeables a $ 62,00 recibidas, sin factura al cierre. El ST-10 lista $ -2.480,00. La recepción ya registró las existencias contra la variación de existencias, así que el ajuste de cierre presenta la compra: débito 601100 $ 2.480,00, crédito 211100 Facturas por recibir $ 2.480,00 para Mayorista Sendero LLC, con fecha 13/12/2026, revertido en borrador el 01/01/2027. El PU-01 levanta la misma orden por $ 2.480,00.

**4. Mercadería facturada y no recibida.** Orden P00011: 200 Medias de merino a $ 7,50 facturadas (TW-55377) y no recibidas. El ST-10 lista $ 1.500,00, con el veredicto *Ajuste de cierre*: débito 121100 Productos por recibir (Existencias por recibir), crédito 611100 Variación de mercadería. El PU-02 levanta la misma orden.

**5. Un conteo registrado en las compras.** La ubicación de ajustes de inventario de la empresa registra en 601100, así que las 3 zapatillas que faltaron en el conteo ($ 144,00) fueron a las compras. El ST-03 levanta el faltante; el ST-10 levanta el asiento de almacén en las compras, y su reclasificación (crédito 601100, débito 611100, $ 144,00) se prepara en borrador.

**6. Un asiento manual.** Los $ 320,00 de bolsas y etiquetas llevados de las compras a los suministros de tienda los lista el ST-10 para que decida Contabilidad; no se prepara nada.

La diferencia abierta de la corrida, $ -1.210,00, es el residuo del ST-01 ($ -1.066,00) más el faltante del ST-03 ($ -144,00): el ST-10, el PU-01 y el PU-02 no se suman a ella.

## Errores frecuentes

| Qué ve | Por qué | Cómo corregirlo |
|---|---|---|
| ST-01 y ST-10 *No se pudo evaluar*, *método de inventario* | La empresa no ha respondido el método de inventario. | Indíquelo en los ajustes. |
| ST-01 *No se pudo evaluar*, permanente pero sin circuito | La empresa lleva un inventario permanente, su plan necesita circuitos y no hay ninguno declarado. | Declare los circuitos. |
| *El circuito … no tiene ninguna cuenta asignada para …* | Un rol del circuito no tiene cuenta para esa empresa. | Asigne el rol en Funciones de cuenta por empresa. |
| El residuo es el total de las compras | La variación de existencias no se está registrando: el circuito no se lleva, o la empresa en realidad es periódica. | Revise el método de inventario y las cuentas de las categorías. |
| El ST-10 explica las líneas de compra pero no propone ajuste de cierre | **Existencias por recibir** o **Facturas por recibir** no tiene cuenta; la nota del veredicto nombra el rol que falta. | Asigne el rol. |
| Un residuo que vuelve después de la reclasificación | La cuenta de la categoría o de la ubicación sigue enviando asientos de almacén a las compras. | Corrija la cuenta que nombra la línea del desglose. |

## Preguntas frecuentes

**Uso la valoración estándar de Odoo: ¿necesito circuitos?**
No. El ST-01 y el ST-10 dicen entonces que no aplican, y por qué. El PU-01 y el PU-02 leen sus recepciones y facturas pendientes, y el ST-02 y el ST-03, su conteo.

**¿Registra algo?**
No. Los ajustes de cierre y la reclasificación se escriben en borrador solo cuando usted los pide; Contabilidad los contabiliza.

**¿Por qué el ST-10 no mueve la diferencia abierta?**
Porque explica el mismo importe que el ST-01, pieza por pieza: sumar ambos contaría el residuo dos veces.

**Una sucursal de una empresa: ¿declara sus propios circuitos?**
No. Usa los circuitos de su empresa matriz y se mide con sus propios asientos.

**¿Una empresa puede tener varios circuitos?**
Sí, uno por tipo de mercadería. Cada uno levanta su propio hallazgo.

## Soporte

Consultas, instalación, adaptaciones y traducciones: escriba a **{{support}}**, {{author}}. Indíquenos su versión de Odoo y, si es un problema, envíe una captura de pantalla.
