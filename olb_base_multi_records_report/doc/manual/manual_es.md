---
title: Informes PDF consolidados
subtitle: Permite que otros módulos impriman los registros seleccionados como un solo documento, en lugar de uno por registro.
edition: Community y Enterprise
---

## Introducción

Cuando se imprimen varios registros a la vez, Odoo trata el PDF como un conjunto de documentos, uno por registro: cada registro empieza un documento con su propio encabezado y, si el informe guarda el PDF, cada parte se guarda como adjunto de su registro. Un registro que ya tiene su PDF guardado se toma del adjunto y no se vuelve a generar.

Algunos informes, en cambio, deben presentar todos los registros juntos: un resumen, una lista o un ticket que reúne varios registros con totales generales. Este módulo técnico permite que otros módulos declaren esos informes. Para ellos:

- todos los registros seleccionados se presentan en **un solo documento**, ordenados por ID;
- la plantilla del informe recibe **todos los registros a la vez**, aunque alguno tenga un PDF guardado, así que puede mostrarlos como una lista continua y calcular totales;
- el documento se asocia al **primer registro** (el de menor ID), así que los informes que guardan su PDF como adjunto siguen funcionando.

Los demás informes conservan el comportamiento de Odoo. El módulo no cambia ningún informe por sí solo: se instala con los módulos que lo usan.

![Tres sesiones impresas con un informe estándar (tres documentos) y con un informe declarado (un solo documento con el total). Diagrama: el módulo no tiene pantallas propias.](images/es/01_consolidated.png)

### Qué incluye

| Función | Qué hace |
|---|---|
| Informes declarados | Un método que otros módulos extienden para declarar sus informes consolidados. |
| Un solo documento | Los registros seleccionados se presentan juntos, en un solo PDF, ordenados por ID. |
| Todos los registros en la plantilla | La plantilla recibe la selección completa en `docs`, para listas continuas y totales. |
| Adjuntos | El documento consolidado se guarda en el primer registro cuando el informe guarda su PDF. |
| Sin cambios en el resto | Los informes no declarados se imprimen como en Odoo. |

### Para quién es

Para quienes instalan módulos que lo usan (se instala solo con ellos) y para desarrolladores que necesitan un informe PDF que reúna varios registros en un solo documento.

## Requisitos e instalación

### Compatibilidad

| | |
|---|---|
| Versión de Odoo | 19.0 |
| Edición | Community y Enterprise (instalación propia u Odoo.sh) |
| Aplicaciones requeridas | Ninguna |
| Lo usan | *POS Session Report Ticket* (punto de venta): su ticket agrupado imprime varias sesiones en un solo documento. Ese módulo no es obligatorio. |
| Licencia | LGPL-3, gratis. Parte del código está adaptado de Odoo (© Odoo S.A., LGPL-3). |
| Idiomas | Sin textos propios: no necesita traducción. |

### Instalación

Se instala automáticamente con los módulos que dependen de él. También se puede instalar solo, desde <span class="menu">Aplicaciones</span> (busca **Base Multi Records Report**), pero no cambia nada hasta que un módulo declare un informe.

## Configuración

No hay nada que configurar: no tiene ajustes, menús ni campos. Los informes consolidados los declara cada módulo que lo usa.

## Para desarrolladores

### Declarar un informe consolidado

Hereda `ir.actions.report` y agrega el nombre técnico del informe (el campo *Nombre de la plantilla*, `report_name`, de la acción de informe) a la lista que devuelve `_get_report_ref_special_multi_records`:

```python
from odoo import models


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _get_report_ref_special_multi_records(self):
        res = super()._get_report_ref_special_multi_records()
        res.append("my_module.report_sessions_summary")
        return res
```

Agrega el módulo a las dependencias de tu manifiesto:

```python
"depends": ["olb_base_multi_records_report"],
```

### La plantilla

La plantilla recibe en `docs` todos los registros seleccionados, ordenados por ID. Llama al diseño del documento una sola vez, con el primer registro como `o`, y recorre `docs` dentro de la página:

```xml
<template id="report_sessions_summary">
    <t t-call="web.html_container">
        <t t-set="o" t-value="docs[0]"/>
        <t t-call="web.external_layout">
            <div class="page">
                <h2>Sessions summary</h2>
                <table class="table table-sm">
                    <tr t-foreach="docs" t-as="session">
                        <td t-out="session.name"/>
                        <td class="text-end" t-out="session.total_payments_amount"/>
                    </tr>
                </table>
                <p>Total: <t t-out="sum(docs.mapped('total_payments_amount'))"/></p>
            </div>
        </t>
    </t>
</template>
```

Así el documento lleva un solo encabezado, y su parte marcada con el primer registro coincide con el registro al que se asocia (lo que Odoo exige para guardar el PDF como adjunto).

### Cómo funciona

| | Informe no declarado | Informe declarado |
|---|---|---|
| Documentos | Uno por registro | Uno para todos |
| Registros que recibe la plantilla | Los que no tienen PDF guardado | Todos los seleccionados, ordenados por ID |
| Adjunto (si el informe guarda el PDF) | Uno en cada registro | Uno, en el primer registro |

## Limitaciones

- Para consolidar, el módulo asume el paso de Odoo que prepara los PDF (`_render_qweb_pdf_prepare_streams`) para todos los informes, con el mismo código de Odoo 19 para los no declarados. Si otro módulo también modifica ese paso, pruébalos juntos.
- Si un informe declarado reutiliza el PDF guardado (*Volver a cargar desde archivo adjunto*), se devuelve tal cual el documento guardado en el primer registro, aunque la selección sea otra.

## Preguntas frecuentes

**¿Cambia mis informes actuales?**
No. Solo los informes que un módulo declare se consolidan; los demás se imprimen como en Odoo.

**¿Por qué aparece instalado si no lo instalé?**
Lo instaló un módulo que lo usa, por ejemplo *POS Session Report Ticket*.

**¿Se puede desinstalar?**
Solo junto con los módulos que dependen de él.

**¿Funciona con Odoo Community?**
Sí.

## Soporte

Para consultas o ayuda con el módulo, escribe a **{{support}}**. Indica tu versión y edición de Odoo y, si puedes, adjunta una captura. Personalizaciones a pedido.
