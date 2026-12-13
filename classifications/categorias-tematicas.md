---
type: Classification
title: "Categorías Temáticas del Anuario Estadístico (dab_dac_id)"
description: "Lista controlada de los 9 códigos de categorías temáticas (1–9) del Anuario Estadístico Municipal de La Paz con vigencia temporal semiabierta [valid_from, valid_to)."
resource: "/classifications/categorias-tematicas.csv"
tags:
  - clasificador
  - categorias-tematicas
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: dp-clasificaciones
    resource: "/classifications/datapackage.yaml"
    title: "Data Package de Clasificaciones del Anuario Estadístico Municipal de La Paz"
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
  - id: regla-dab59
    resource: "/rules/clasificacion-anomala-dab59.md"
    title: "Anomalía de Clasificación Temática en Registro dab_id=59"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  metadata:
    - path: /classifications/datapackage.yaml
      sha256: cb152ab2237019d3015b1c5408247bae09f25fe1e320263f388779f9e2c2700e
      standard: datapackage/2.0
  contracts:
    - path: /classifications/categorias-tematicas.schema.json
      sha256: 120155a16fe4bcdbcd390f2c9572e9685d1394c36a4080ead54268e25368cf67
      standard: tableschema/2.0
  distributions:
    - path: /classifications/categorias-tematicas.csv
      sha256: 92337d7760d683e53ce263128ad2d73b14502bb6ff9ced375be408faec79e3df
      media_type: text/csv
      byte_size: 1964
---

# Categorías Temáticas del Anuario Estadístico (`dab_dac_id`)

Catálogo tabular de los 9 códigos temáticos (`code`, `label`, `parent_code`, `valid_from`, `valid_to`, `notes`) vigentes desde `2023-09-20` (fecha mínima de registro observada en `dab_fecha_registro`).[^dp-clasificaciones][^catalogo-ejemplo]

Los códigos, etiquetas y notas de cobertura viven en `categorias-tematicas.csv` y no se duplican en Markdown. Debido a que el servicio de origen expone únicamente el identificador numérico `dab_dac_id`, las etiquetas descriptivas se derivan fielmente de las 60 series contenidas en la captura de referencia.

## Advertencia de Calidad en Origen

El registro `dab_id=59` (*Residuos sólidos transportados a los rellenos sanitarios...*, archivo `3.01.01.02.08.csv`) figura en origen bajo la categoría `4` en lugar de la categoría `9`; consultar [Anomalía de Clasificación Temática en Registro dab_id=59](../rules/clasificacion-anomala-dab59.md) para el criterio analítico.[^regla-dab59]

[^dp-clasificaciones]: Data Package y Table Schema de `categorias-tematicas.csv`.
[^catalogo-ejemplo]: Captura JSON de referencia (`examples/response.json`) con los códigos `dab_dac_id` `1`–`9`.
[^regla-dab59]: Regla que documenta la asignación anómala de `dab_id=59` entre las categorías `4` y `9`.
