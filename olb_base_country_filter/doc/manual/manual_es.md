---
title: Pantallas por país
subtitle: Muestra los campos de una localización solo a las compañías de su país.
edition: Community y Enterprise
---

## Introducción

Los módulos de localización agregan campos que solo tienen sentido para un país, como la clasificación peruana de las cuentas para el balance de comprobación. En una base de datos con compañías de varios países, mostrar esos campos a todas solo recarga las pantallas y deja a los usuarios preguntándose qué deben completar.

Este módulo técnico adapta las pantallas al país de la compañía con la que trabaja el usuario. Los módulos que se apoyan en él declaran qué campos son de qué países, y los formularios, listas y tarjetas kanban de las demás compañías no los muestran. Por sí solo no hace nada: se instala con los módulos que lo usan.

### Qué incluye

| Función | Qué hace |
|---|---|
| Formularios y kanban | Los campos de otro país se ocultan. |
| Listas | Sus columnas se quitan, y tampoco se ofrecen entre las columnas opcionales. |
| Selector de compañía | Al cambiar de compañía se ven las pantallas del país de la nueva. |
| Nada que configurar | Los módulos que lo usan declaran sus campos; no hay configuración. |

### Para quién es

Grupos con compañías en más de un país, y desarrolladores de módulos de localización que quieren que sus campos no estorben a los demás países.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 18.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Ninguna |
| Idiomas | Inglés, español |

### Instalación

Se instala automáticamente con los módulos que dependen de él, como el balance de comprobación peruano. También se puede instalar solo desde <span class="menu">Aplicaciones</span>, pero no cambia nada hasta que un módulo lo use.

## Configuración

No hay nada que configurar. Lo que decide qué ve cada usuario es el **País** de la compañía con la que trabaja, indicado en la compañía: <span class="menu">Ajustes › Usuarios y empresas › Empresas</span>, campo **País** de la dirección. Una compañía sin país no ve ninguno de los campos declarados para un país.

## Cómo se ve

La base de ejemplo tiene una compañía peruana, Cumbre Outdoor S.A.C., y otra de Estados Unidos, Cumbre Outdoor USA Inc., y el balance de comprobación peruano instalado. Ese módulo declara dos campos de las cuentas para Perú: **Tipo (EERR) de la cuenta** y **Tipo (EERR) efectivo**.

### La ficha de la cuenta

En la compañía peruana, la ficha de una cuenta muestra los dos campos peruanos, debajo de Grupo:

![La cuenta 6011000 Mercaderías de Cumbre Outdoor S.A.C., compañía activa arriba a la derecha, con los campos Tipo (EERR) de la cuenta (vacío) y Tipo (EERR) efectivo (Resultado por naturaleza) debajo de Grupo 60 COMPRAS](images/es/01_country_company.png)

Al cambiar a la compañía de Estados Unidos arriba a la derecha, la ficha de una cuenta de esa compañía no los muestra: Empresas viene justo después de Grupo.

![La cuenta 443000 Pérdida por diferencia de efectivo de Cumbre Outdoor USA Inc., compañía activa arriba a la derecha: después de Grupo viene Empresas, sin los campos peruanos](images/es/02_other_company.png)

### La lista del plan de cuentas

En las listas el módulo va más allá: la columna se quita de la vista. En la compañía peruana, <span class="menu">Contabilidad › Configuración › Plan de cuentas</span> ofrece las dos columnas peruanas entre las columnas opcionales, y se pueden mostrar:

![El plan de cuentas de Cumbre Outdoor S.A.C.: el menú de columnas opcionales ofrece Tipo (EERR) de la cuenta, marcada y mostrada como columna, y Tipo (EERR) efectivo](images/es/03_list_country.png)

En la compañía de Estados Unidos, la misma lista ni siquiera las ofrece:

![El plan de cuentas de Cumbre Outdoor USA Inc.: el menú de columnas opcionales lista Grupo, No comercial, Impuestos predeterminados, Etiquetas y Diarios permitidos, sin las columnas peruanas](images/es/04_list_other.png)

## Ejemplos resueltos

### Caso 1. Un usuario que trabaja para las dos compañías

Un usuario con acceso a las dos compañías abre el plan de cuentas en Cumbre Outdoor S.A.C. y agrega la columna *Tipo (EERR) de la cuenta* para clasificar las cuentas. Luego cambia a Cumbre Outdoor USA Inc. en el selector de compañía: el mismo menú abre el plan de cuentas sin la columna peruana, y en las fichas de las cuentas después de Grupo viene Empresas. Al volver a Cumbre Outdoor S.A.C., la columna aparece de nuevo.

### Caso 2. Varias compañías seleccionadas a la vez

Cuando el usuario marca varias compañías en el selector, las pantallas siguen a la **activa**, la que se muestra arriba a la derecha. Con Cumbre Outdoor S.A.C. activa y Cumbre Outdoor USA Inc. también marcada, los campos peruanos se muestran, también en las cuentas de Estados Unidos de la lista.

## Conviene saber

- **Solo cambian las pantallas.** Los campos conservan sus valores; las búsquedas, filtros, exportaciones y reportes no se ven afectados.
- **Qué se oculta lo decide el módulo que declara los campos**, no este. Los campos que ningún módulo declara se muestran siempre.
- **Las vistas se preparan una vez por compañía** y se guardan en caché, así que cambiar de compañía no cuesta nada después de la primera vez.
- **Las personalizaciones de estas vistas** (con Studio o heredando la vista) siguen funcionando: el módulo solo agrega la invisibilidad al cargar la vista.

## Errores frecuentes y cómo corregirlos

| Problema | Causa | Solución |
|---|---|---|
| Una compañía peruana no ve los campos peruanos. | La compañía no tiene País, o tiene otro. | Indica Perú como País de la dirección de la compañía. |
| Los campos se ven en una compañía de otro país. | Hay varias compañías seleccionadas y la activa es la peruana. | Haz activa la otra compañía. |

## Para desarrolladores

Un módulo declara sus campos en `_get_view` del modelo:

```
@api.model
def _get_view(self, view_id=None, view_type='form', **options):
    arch, view = super()._get_view(view_id, view_type, **options)
    tags = [('field', 'l10n_pe_type_group')]
    countries = [self.env.ref('base.pe')]
    return self._tags_invisible_per_country(arch, view, view_type, tags, countries)
```

| Argumento | Qué recibe |
|---|---|
| `tags` | Una lista de pares `(etiqueta, nombre)`, como `('field', 'vat')`, `('group', 'extra_info')` o `('page', 'legal')`. Cada par alcanza a todos los elementos `//etiqueta[@name='nombre']` de la vista. Lo que no sea un par se ignora. |
| `countries` | Una lista de registros `res.country`. Si el país de la compañía activa está en ella, la vista se devuelve sin cambios. |

En formularios y kanban los elementos reciben `invisible="1"`; en listas, `column_invisible="True"`. Los demás tipos de vista no cambian. Una lista vacía de etiquetas o de países deja la vista sin cambios. La clave de caché de las vistas incluye la compañía, de modo que cada una recibe su propia versión.

## Preguntas frecuentes

**¿Oculta los datos a los usuarios de otros países por seguridad?**
No. Es una adaptación de las pantallas, no un permiso de acceso. Para restringir el acceso usa reglas de registro o grupos.

**¿Funciona con Odoo Community?**
Sí. Solo depende del módulo base.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
