---
type: Reference
title: "Datos Abiertos La Paz — Guía del Repositorio ODKN"
description: "Documentación operativa del bundle ODKN v0.4 para el Anuario Estadístico Municipal de La Paz y su pipeline ETL hacia Kaggle."
tags:
  - odkn
  - okf
  - lapaz
  - datos-abiertos
  - "TLP:CLEAR"
sources:
  - id: gamlp-portal
    resource: https://sitservicios.lapaz.bo/portal-estadistico/
    title: "Portal Estadístico Municipal de La Paz (GAMLP)"
  - id: odkn-spec
    resource: https://github.com/andres-chirinos/odkn
    title: "Especificación y CLI de Open Data Knowledge Network (ODKN)"
  - id: kaggle-mirror
    resource: https://www.kaggle.com/datasets/sociest/datos-abiertos-lapaz
    title: "Dataset espejo en Kaggle: sociest/datos-abiertos-lapaz"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
---

# Datos Abiertos La Paz (ODKN v0.4)

Este repositorio mantiene un bundle autoexplicativo conforme a **OKF v0.3** y **ODKN v0.4**[^odkn-spec] junto con el pipeline ETL trimestral que extrae el catálogo y las tablas CSV del **Anuario Estadístico Municipal de La Paz** publicado por el Gobierno Autónomo Municipal de La Paz (GAMLP)[^gamlp-portal] y las distribuye en Kaggle[^kaggle-mirror].

## Navegación del Bundle

El punto de entrada normativo del catálogo es [`index.md`](index.md) y su bitácora cronológica vive en [`log.md`](log.md).

| Directorio | Plano / Capa ODKN | Contenido |
| :--- | :--- | :--- |
| [`datasets/`](datasets/index.md) | Plano 0 y 1 | Catálogo maestro del Anuario Estadístico, inventario de 60 series CSV, `datapackage.yaml`, Table Schema 2.0 y contrato ODCS v3.2.0. |
| [`classifications/`](classifications/index.md) | Plano 0 y 1 | Listas controladas de categorías temáticas (`dab_dac_id`) y fuentes institucionales (`GAMLP`, `INE`, `UDAPE`). |
| [`crosswalks/`](crosswalks/index.md) | Plano 0 y 1 | Tabla de normalización de las 33 variantes crudas de `dab_fuente` hacia códigos institucionales canónicos. |
| [`variables/`](variables/index.md) | Plano 1 | Variables semánticas Contract-First DRY enlazadas a `datasets/datapackage.yaml` e indexadas con `odkn schema-index`. |
| [`concepts/`](concepts/index.md) | Plano 1 | Taxonomía SKOS del Anuario Estadístico Municipal de La Paz. |
| [`services/`](services/index.md) | Plano 0 y 1 | Especificación OpenAPI 3.1.0 del proxy HTTP del Portal Estadístico GAMLP. |
| [`computations/`](computations/index.md) | Plano 1 | `Attested Computation` del flujo ETL reproducible y verificación SHA-256. |
| [`rules/`](rules/index.md) | Plano 1 | Reglas metodológicas (`normalizacion-fuentes-gamlp` y `clasificacion-anomala-dab59`). |
| `.odkn/access/` y `.odkn/policy/` | Capas 2 y 3 | Descriptores de acceso (`tabular-descriptor`, `data-service`) y hints de gobernanza ODRL 2.2 / `TLP:CLEAR` (`authoritative: false`). |

## Pipeline ETL Automatizado

El flujo de GitHub Actions (`.github/workflows/pipeline.yml`) se ejecuta cada trimestre (`0 0 1 1,4,7,10 *`) o de forma manual (`workflow_dispatch`):

1. Ejecuta `notebooks/extract.ipynb` con `papermill`, descargando el índice (`data/indice.parquet`) y las series CSV (`data/datasets/<dab_id>.csv`).
2. Calcula el hash determinístico del árbol `data/` mediante `scripts/data_sha.py` y lo compara contra `.repo_state/data.sha256`.
3. Si detecta cambios, publica la nueva versión en `sociest/datos-abiertos-lapaz` mediante `scripts/upload_kaggle.py` y actualiza `.repo_state/data.sha256`.

## Validación ODKN Local

```bash
pip install "git+https://github.com/andres-chirinos/odkn.git#subdirectory=usecases/odkn/python"
odkn validate . --strict --check-crosswalk --json
odkn check-crosswalk . --strict --json
odkn schema-index . --check
odkn verify . --all --min-trust discovery --json
```

[^gamlp-portal]: Portal Estadístico del Gobierno Autónomo Municipal de La Paz.
[^odkn-spec]: Repositorio de referencia de la especificación OKF/ODKN y CLI `odkn`.
[^kaggle-mirror]: Distribución espejo en Kaggle (`sociest/datos-abiertos-lapaz`).
