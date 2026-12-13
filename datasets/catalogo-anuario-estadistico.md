---
type: Dataset
title: "Catálogo del Anuario Estadístico Municipal de La Paz"
description: "Índice maestro de las 60 series estadísticas activas publicadas por el Portal Estadístico del GAMLP, con contratos Frictionless Table Schema 2.0 y ODCS v3.2.0."
resource: "/examples/response.json"
tags:
  - dataset
  - catalogo
  - lapaz
  - anuario-estadistico
  - gamlp
  - "TLP:CLEAR"
status: stable
sources:
  - id: snapshot-json
    resource: "/examples/response.json"
    title: "Captura JSON de referencia del catálogo del Anuario Estadístico (60 series)"
  - id: contrato-odcs
    resource: "/datasets/catalogo-anuario-estadistico.odcs.yaml"
    title: "Contrato ODCS v3.2.0 del Catálogo del Anuario Estadístico"
  - id: api-portal
    resource: "/services/portal-estadistico-api.md"
    title: "API Proxy del Portal Estadístico Municipal de La Paz (GAMLP)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  coverage:
    temporal:
      start: "1992-01-01"
      end: "2023-12-31"
      accrual_periodicity: "P1Y"
    spatial_bbox: [-68.25, -16.65, -68.00, -16.40]
  metadata:
    - standard: datapackage/2.0
      path: /datasets/datapackage.yaml
      sha256: 455968097b29cf7a32a9e42b2e1fc133cd4af3ef897b3a14d917fe8593bf6a9d
  contracts:
    - standard: tableschema/2.0
      path: /datasets/catalogo-anuario-estadistico.schema.json
      sha256: 2df0470ffc8eab6ed785300dfe307c7edc6e812717dbaf1fbf2ba6f48b6f3b16
      format: json
    - standard: odcs/3.2.0
      path: /datasets/catalogo-anuario-estadistico.odcs.yaml
      sha256: dd4f2639da193d194ae4799c5e8b7d8f5055236bcea8eca9501d75f0e20a73a9
      format: json
  distributions:
    - path: /examples/response.json
      sha256: cfe94e14310afb535a28fb175165fe659555e82aed01b2502711902cfcb548a7
      format: json
      media_type: application/json
      byte_size: 43583
    - ref: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz
      format: parquet
      media_type: application/vnd.apache.parquet
  lineage:
    - relation: prov:wasDerivedFrom
      path: /services/portal-estadistico-api.md
    - relation: prov:wasGeneratedBy
      path: /computations/extraer-catalogo-gamlp.md
  relations:
    - predicate: dct:spatial
      ref: wd:Q1491
    - predicate: skos:broader
      path: /concepts/anuario-estadistico-lapaz.md
    - predicate: dcat:theme
      path: /classifications/categorias-tematicas.md
---

# Catálogo del Anuario Estadístico Municipal de La Paz

Conjunto de metadatos estructurados que inventaría las 60 series estadísticas activas (`dab_id` del `2` al `61`, edición `dab_anr_id = 2`) expuestas por el [API Proxy del Portal Estadístico Municipal de La Paz](../services/portal-estadistico-api.md) dentro del dominio [Anuario Estadístico Municipal de La Paz](../concepts/anuario-estadistico-lapaz.md).[^snapshot-json] [^api-portal]

## Contratos y arquitectura Contract-First

En cumplimiento del principio Contract-First (DRY), la estructura física, los tipos de columna y las restricciones de dominio de los 12 campos residen exclusivamente en los contratos técnicos `catalogo-anuario-estadistico.schema.json`, `datapackage.yaml` y `catalogo-anuario-estadistico.odcs.yaml`, así como en la tabla sintetizada de [Variables](../variables/index.md).[^contrato-odcs]

El acuerdo de frescura de sincronización trimestral (`P3M`) se declara únicamente en `slaProperties` dentro de `catalogo-anuario-estadistico.odcs.yaml` para evitar duplicación con el frontmatter.

## Variables semánticas y consumo

- **Categoría temática (`dab_dac_id`)**: documentada en [Categoría Temática del Catálogo](../variables/dab_dac_id.md) y gobernada por [Categorías Temáticas](../classifications/categorias-tematicas.md).
- **Entidad fuente (`dab_fuente`)**: documentada en [Entidad Fuente Productora](../variables/dab_fuente.md) con mapeo normalizado hacia fuentes institucionales canónicas.
- **Nombre de archivo (`dab_nombre_archivo`)**: documentado en [Nombre del Archivo CSV Fuente](../variables/dab_nombre_archivo.md), incluyendo la convención jerárquica del Anuario y el prefijo de marca temporal en `dab_id=4`.
- **Series descargables asociadas**: inventariadas en [Series Temáticas del Anuario Estadístico Municipal de La Paz](series-anuario-estadistico.md) y producidas por [Extracción y Verificación SHA-256 del Catálogo del GAMLP](../computations/extraer-catalogo-gamlp.md).

[^snapshot-json]: Captura JSON de referencia `examples/response.json` con 60 registros activos del catálogo.
[^contrato-odcs]: Contrato de datos ODCS v3.2.0 (`datasets/catalogo-anuario-estadistico.odcs.yaml`) con SLA de frescura `P3M`.
[^api-portal]: Servicio HTTP proxy del Portal Estadístico del GAMLP (`services/portal-estadistico-api.md`).
