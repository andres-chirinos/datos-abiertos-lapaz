---
type: Classification
title: "Fuentes Institucionales del Anuario Estadístico de La Paz"
description: "Lista controlada y jerárquica de códigos canónicos de productores institucionales (GAMLP, secretarías, empresas municipales, subalcaldías, INE y UDAPE) observados en dab_fuente."
resource: "/classifications/fuentes-institucionales.csv"
tags:
  - clasificador
  - fuentes-institucionales
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: dp-clasificaciones
    resource: "/classifications/datapackage.yaml"
    title: "Data Package de Clasificaciones del Anuario Estadístico Municipal de La Paz"
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
  - id: regla-fuentes
    resource: "/rules/normalizacion-fuentes-gamlp.md"
    title: "Regla de Normalización de Fuentes Institucionales (dab_fuente)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  metadata:
    - path: /classifications/datapackage.yaml
      sha256: cb152ab2237019d3015b1c5408247bae09f25fe1e320263f388779f9e2c2700e
      standard: datapackage/2.0
  contracts:
    - path: /classifications/fuentes-institucionales.schema.json
      sha256: ff1658cdb44be82fd977cd88fac3bf863ec1d07094fb9dbb6bd6be8dabbf755a
      standard: tableschema/2.0
  distributions:
    - path: /classifications/fuentes-institucionales.csv
      sha256: 682b8c253bc690a7a51ac35e9352abc3441585bb6f376ab3fdc47e58657037d0
      media_type: text/csv
      byte_size: 2882
---

# Fuentes Institucionales del Anuario Estadístico de La Paz

Catálogo tabular jerárquico (`code`, `label`, `parent_code`, `valid_from`, `valid_to`, `notes`) de los 16 códigos institucionales canónicos derivados de todos los productores presentes en el campo `dab_fuente` del catálogo municipal.[^dp-clasificaciones][^catalogo-ejemplo]

Los códigos, relaciones padre-hijo (`GAMLP` como entidad matriz de las 9 secretarías municipales, 3 empresas/entidades descentralizadas y `Subalcaldías`, junto con las entidades nacionales `INE` y `UDAPE`) y fechas de vigencia viven en `fuentes-institucionales.csv` y no se duplican en Markdown.

Para la correspondencia exacta desde las variantes textuales crudas de `dab_fuente` —incluyendo limpieza de espacios, retiro del prefijo `"Fuente: "` y reparto ponderado `0.50` / `0.50` de coautorías— consultar [Crosswalk de Normalización de Fuentes Institucionales](../crosswalks/fuentes-normalizacion.md) y [Regla de Normalización de Fuentes Institucionales](../rules/normalizacion-fuentes-gamlp.md).[^regla-fuentes]

[^dp-clasificaciones]: Data Package y Table Schema de `fuentes-institucionales.csv`.
[^catalogo-ejemplo]: Captura JSON de referencia (`examples/response.json`) con 33 cadenas crudas en `dab_fuente`.
[^regla-fuentes]: Criterios metodológicos de agrupación jerárquica y coautoría para `dab_fuente`.
