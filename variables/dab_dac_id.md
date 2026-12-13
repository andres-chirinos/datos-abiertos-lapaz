---
type: Variable
title: "Categoría Temática del Catálogo (`dab_dac_id`)"
description: "Definición semántica Contract-First del código numérico de categoría temática (1 a 9) enlazado al contrato físico y a la clasificación oficial del Anuario."
resource: "/datasets/datapackage.yaml#catalogo_anuario/dab_dac_id"
tags:
  - variable
  - clasificacion
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: contrato-dp
    resource: "/datasets/datapackage.yaml"
    title: "Data Package del Anuario Estadístico Municipal de La Paz"
  - id: clasificador-categorias
    resource: "/classifications/categorias-tematicas.md"
    title: "Clasificación de Categorías Temáticas del Anuario Estadístico"
  - id: regla-dab59
    resource: "/rules/clasificacion-anomala-dab59.md"
    title: "Regla de clasificación anómala en dab_id=59"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  relations:
    - predicate: dct:conformsTo
      path: /classifications/categorias-tematicas.md
    - predicate: skos:exactMatch
      path: /classifications/categorias-tematicas.md
---

# Categoría Temática del Catálogo (`dab_dac_id`)

Asigna cada serie de [Catálogo del Anuario Estadístico Municipal de La Paz](../datasets/catalogo-anuario-estadistico.md) y [Series Temáticas del Anuario Estadístico Municipal de La Paz](../datasets/series-anuario-estadistico.md) a una de las 9 categorías temáticas definidas por el Portal Estadístico del GAMLP.[^contrato-dp]

El tipo físico (`integer`) y el rango permitido (`1` a `9`) residen exclusivamente en `catalogo-anuario-estadistico.schema.json` y `catalogo-anuario-estadistico.odcs.yaml`. Los códigos vigentes y sus etiquetas oficiales se gobiernan mediante [Categorías Temáticas](../classifications/categorias-tematicas.md).[^clasificador-categorias]

## Anomalía conocida en origen

En la captura de referencia del portal, la serie `dab_id=59` (*RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, 2010-2022 (p)*) figura registrada con `dab_dac_id=4` en lugar de la categoría `9` (gestión de residuos sólidos). Los consumidores analíticos deben consultar [Regla de clasificación anómala en dab_id=59](../rules/clasificacion-anomala-dab59.md) antes de agregar indicadores por categoría temática.[^regla-dab59]

[^contrato-dp]: Data Package y Table Schema de `catalogo_anuario` (`datasets/datapackage.yaml`).
[^clasificador-categorias]: Clasificador de categorías temáticas (`classifications/categorias-tematicas.md`).
[^regla-dab59]: Regla documental sobre la asignación anómala de categoría para `dab_id=59`.
