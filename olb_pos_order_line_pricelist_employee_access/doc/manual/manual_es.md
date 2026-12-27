---
title: POS Order Line Pricelist Employee Access
subtitle: Elegir la lista de precios de una línea cambia su precio: solo lo hacen los empleados con el acceso para cambiar el precio, en la caja y en el servidor.
edition: Community y Enterprise
---

## Introducción

Con **POS Employee Access**, cada empleado tiene, entre otros, el acceso **Cambiar el precio**: sin él, la tecla **Precio** del teclado numérico queda desactivada. Con **POS Order Line Pricelist**, el cajero cambia el precio de una línea eligiendo su lista de precios.

Sin este puente, un empleado que no puede cambiar precios igual podría bajar uno eligiendo una lista más barata para la línea. Este puente gratuito, que se instala solo con los dos módulos cuando está entre los tuyos, hace que la lista de una línea siga el mismo acceso.

### Qué incluye

| Función | Qué hace |
|---|---|
| Un solo acceso para los precios | Un cajero sin el acceso **Cambiar el precio** no tiene el botón **Lista de precios de la línea** (junto a **Nota** o en las acciones), y al agregar un producto no se le pregunta la lista. |
| El cajero del momento | Cuenta el acceso del empleado que ingresó; sin ingreso de empleados, el del empleado del usuario. Un usuario sin empleado no tiene restricciones, como en POS Employee Access. |
| Además de las otras reglas | El acceso solo reduce quién elige: con **Solo los gerentes cambian la lista de una línea** o **Control de precios**, el cajero además debe ser de los que pueden (gerentes, empleados avanzados, quienes tienen **Cambiar la lista de precios de las líneas del PdV**). |
| Validado en el servidor | Una línea elegida por un cajero sin el acceso (una orden hecha sin conexión antes de que cambiara el acceso, una llamada manipulada) conserva su precio, pierde la lista y la orden lo anota en su historial. |
| Devoluciones | Una devolución conserva la lista de la línea que devuelve, la haga quien la haga. |
| Nada que instalar a mano | Se instala solo con POS Order Line Pricelist y POS Employee Access cuando está entre tus módulos: descárgalo también. No tiene campos, menús ni ajustes propios. |

## Requisitos e instalación

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Punto de venta, Empleados |
| Módulos requeridos | POS Order Line Pricelist, POS Employee Access |
| Idiomas | Inglés, español. Otros idiomas a pedido. |

Es gratuito, pero Odoo Apps no lo descarga con los dos módulos: descárgalo junto con ellos. Ya entre tus módulos, se instala solo en cuanto están instalados los dos. Si ya lo estaban antes de que llegara, instálalo a mano:

<ol class="steps">
<li>Copia la carpeta del módulo en tu ruta de addons (o agrégala a tu repositorio de Odoo.sh).</li>
<li>Reinicia el servidor de Odoo.</li>
<li>Ve a <span class="menu">Aplicaciones</span>, haz clic en <span class="menu">Actualizar lista de aplicaciones</span>, busca <strong>POS Order Line Pricelist Employee Access</strong> y haz clic en <span class="menu">Activar</span>.</li>
</ol>

## Configuración

En <span class="menu">Empleados</span>, abre el empleado y, en la pestaña **Ajustes**, sección **Accesos al punto de venta**, desmarca **Cambiar el precio** a quienes no pueden cambiar precios:

![Carolina Ríos no puede cambiar precios](images/es/01_employee.png)

Un acceso cambiado en el backend llega al instante a las cajas abiertas (POS Employee Access).

## En la caja

Carolina Ríos, sin el acceso, agrega la mochila de día: no hay botón de etiqueta junto a **Nota** ni **Lista de precios de la línea** en las acciones, y la tecla **Precio** está desactivada. La línea conserva la lista de la orden:

![Sin lista por línea para Carolina Ríos](images/es/02_till.png)

Martín Salazar, con el acceso, ve el botón y elige la lista de una línea como siempre.

## En el servidor

Cuando llega la orden, el servidor valida el acceso del empleado de la orden (o, sin ingreso de empleados, del empleado de su usuario). Una línea con una lista elegida por un cajero sin el acceso conserva el precio cobrado, pierde la lista y la orden anota: *Estas líneas llegaron con una lista de precios elegida por un cajero que no puede cambiar la lista de una línea*.

## Preguntas frecuentes

**A un gerente le desapareció el botón.**
El empleado del gerente tiene desmarcado **Cambiar el precio**: el acceso también reduce a los gerentes.

**Un cajero con el acceso no ve el botón.**
Con **Solo los gerentes cambian la lista de una línea** o **Control de precios**, solo eligen los gerentes, los empleados avanzados y quienes tienen **Cambiar la lista de precios de las líneas del PdV**. Consulta el manual de POS Order Line Pricelist.

**¿Funciona con Odoo Community?**
Sí. Necesita las aplicaciones Punto de venta y Empleados.

## Soporte

Para preguntas o ayuda con el módulo, escribe a **{{support}}**. Incluye tu versión y edición de Odoo y, si puedes, una captura de pantalla. Personalizaciones a pedido.
