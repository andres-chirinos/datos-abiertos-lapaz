---
type: Dataset
title: "Series Temáticas del Anuario Estadístico Municipal de La Paz"
description: "Colección de las 60 series estadísticas descargables (data/datasets/{dab_id}.csv) distribuidas en 9 categorías temáticas, respaldada por su inventario tabular CSV sin pérdida."
resource: "/datasets/series-anuario-estadistico.csv"
tags:
  - dataset
  - series-temporales
  - lapaz
  - anuario-estadistico
  - gamlp
  - "TLP:CLEAR"
status: stable
sources:
  - id: inventario-csv
    resource: "/datasets/series-anuario-estadistico.csv"
    title: "Inventario tabular CSV de las 60 series temáticas del Anuario Estadístico"
  - id: catalogo-maestro
    resource: "/datasets/catalogo-anuario-estadistico.md"
    title: "Catálogo del Anuario Estadístico Municipal de La Paz"
  - id: notebook-etl
    resource: "/notebooks/extract.ipynb"
    title: "Notebook de extracción de series CSV (data/datasets/{dab_id}.csv)"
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
      path: /datasets/series-anuario-estadistico.schema.json
      sha256: d59462284d7120239d25d35c74d05eec2fd9f23aeaf68de94e1f976a065ea52a
      format: csv
  distributions:
    - path: /datasets/series-anuario-estadistico.csv
      sha256: 201bc7d194059e3999e951997491e3396da55ea03e92f5bf851b5ef73b435100
      format: csv
      media_type: text/csv
      byte_size: 25981
    - ref: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz
      format: csv
      media_type: text/csv
  lineage:
    - relation: prov:wasDerivedFrom
      path: /datasets/catalogo-anuario-estadistico.md
    - relation: prov:wasDerivedFrom
      path: /services/portal-estadistico-api.md
  relations:
    - predicate: dct:spatial
      ref: wd:Q1491
    - predicate: skos:broader
      path: /concepts/anuario-estadistico-lapaz.md
---

# Series Temáticas del Anuario Estadístico Municipal de La Paz

Representa la colección de 60 cuadros estadísticos descargables individualmente como `data/datasets/{dab_id}.csv` (`dab_id` 2 a 61) a través del [API Proxy del Portal Estadístico Municipal de La Paz](../services/portal-estadistico-api.md), organizados en 9 categorías temáticas del [Anuario Estadístico Municipal de La Paz](../concepts/anuario-estadistico-lapaz.md).[^catalogo-maestro] [^notebook-etl]

## Inventario tabular local y distribución en Kaggle

El archivo local `series-anuario-estadistico.csv` materializa de manera determinística y sin pérdida (UTF-8, orden ascendente por `dab_id`) el inventario tabular completo de las 60 series, permitiendo su perfilado estadístico offline con `odkn profile` y la verificación estructural contra `series-anuario-estadistico.schema.json` y `datapackage.yaml`.[^inventario-csv]

Durante cada ejecución del pipeline trimestral ([Extracción y Verificación SHA-256 del Catálogo del GAMLP](../computations/extraer-catalogo-gamlp.md)), las 60 tablas CSV individuales junto con `data/indice.parquet` se publican como nueva versión del dataset en Kaggle (`sociest/datos-abiertos-lapaz`) únicamente cuando el hash de árbol SHA-256 detecta cambios respecto a `.repo_state/data.sha256`.

## Contrato y esquema

De acuerdo con el principio Contract-First (DRY), la definición completa de tipos y restricciones de columna reside exclusivamente en `series-anuario-estadistico.schema.json` y en el índice derivado de [Variables](../variables/index.md). Para interpretar categorías, instituciones fuente y convenciones de nombres de archivo, consultar [Categoría Temática del Catálogo](../variables/dab_dac_id.md), [Entidad Fuente Productora](../variables/dab_fuente.md) y [Nombre del Archivo CSV Fuente](../variables/dab_nombre_archivo.md).

[^inventario-csv]: Inventario CSV `datasets/series-anuario-estadistico.csv` derivado de `examples/response.json`.
[^catalogo-maestro]: Catálogo maestro del Anuario Estadístico (`datasets/catalogo-anuario-estadistico.md`).
[^notebook-etl]: Descarga iterativa de `data/datasets/{dab_id}.csv` en `notebooks/extract.ipynb`.
