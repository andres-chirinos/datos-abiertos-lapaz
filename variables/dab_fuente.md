---
type: Variable
title: "Entidad Fuente Productora (`dab_fuente`)"
description: "Definición semántica Contract-First del campo textual dab_fuente, con referencia a la clasificación canónica de instituciones y su crosswalk de normalización."
resource: "/datasets/datapackage.yaml#catalogo_anuario/dab_fuente"
tags:
  - variable
  - institucional
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: contrato-dp
    resource: "/datasets/datapackage.yaml"
    title: "Data Package del Anuario Estadístico Municipal de La Paz"
  - id: clasificador-fuentes
    resource: "/classifications/fuentes-institucionales.md"
    title: "Clasificación de Fuentes Institucionales del GAMLP"
  - id: crosswalk-fuentes
    resource: "/crosswalks/fuentes-normalizacion.md"
    title: "Crosswalk de Normalización de Fuentes Institucionales"
  - id: regla-fuentes
    resource: "/rules/normalizacion-fuentes-gamlp.md"
    title: "Regla de Normalización de Fuentes Institucionales del GAMLP"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  relations:
    - predicate: skos:closeMatch
      path: /classifications/fuentes-institucionales.md
---

# Entidad Fuente Productora (`dab_fuente`)

Registra la cadena textual original de la secretaría municipal, empresa descentralizada o entidad nacional productora de cada cuadro en [Catálogo del Anuario Estadístico Municipal de La Paz](../datasets/catalogo-anuario-estadistico.md).[^contrato-dp]

El tipo físico (`string`, obligatorio) se define exclusivamente en `catalogo-anuario-estadistico.schema.json`. La taxonomía institucional canónica se documenta en [Fuentes Institucionales](../classifications/fuentes-institucionales.md).[^clasificador-fuentes]

## Caveats de normalización

En la captura de referencia de 60 registros, `dab_fuente` presenta 33 cadenas distintas en crudo (32 tras recortar espacios en blanco al inicio o final), con variantes de prefijo (`"Fuente: "`), múltiples espacios internos, subdirecciones concatenadas y coautorías múltiples (por ejemplo, registros conjuntos de INE y Secretaría Municipal de Planificación o INE y UDAPE).[^regla-fuentes]

Para análisis institucionales reproducibles o conteos por productor sin duplicidad, aplicar el mapeo correctivo declarado en [Crosswalk de Normalización de Fuentes](../crosswalks/fuentes-normalizacion.md) siguiendo los criterios de [Regla de Normalización de Fuentes](../rules/normalizacion-fuentes-gamlp.md).[^crosswalk-fuentes]

[^contrato-dp]: Data Package y Table Schema de `catalogo_anuario` (`datasets/datapackage.yaml`).
[^clasificador-fuentes]: Clasificación canónica de entidades productoras (`classifications/fuentes-institucionales.md`).
[^crosswalk-fuentes]: Tabla de correspondencia correctiva `crosswalks/fuentes-normalizacion.md`.
[^regla-fuentes]: Reglas de limpieza, agrupación y ponderación coautoral (`rules/normalizacion-fuentes-gamlp.md`).
