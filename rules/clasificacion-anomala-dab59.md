---
type: Rule
title: "Anomalía de Clasificación Temática en Registro dab_id=59"
description: "Regla de calidad de datos que documenta la asignación anómala de dab_dac_id=4 en lugar de 9 para la serie dab_id=59 sobre residuos sólidos transportados a rellenos sanitarios."
tags:
  - regla
  - calidad-datos
  - anomalia
  - residuos-solidos
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
  - id: clasificador-categorias
    resource: "/classifications/categorias-tematicas.md"
    title: "Clasificación de Categorías Temáticas del Anuario Estadístico (dab_dac_id)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
---

# Anomalía de Clasificación Temática en Registro `dab_id=59`

En la captura de referencia del catálogo del Portal Estadístico Municipal (`examples/response.json`), el registro **`dab_id=59`** presenta una inconsistencia de clasificación en origen: figura asignado a **`dab_dac_id=4`** (*Catastro y Administración Territorial*) en lugar de **`dab_dac_id=9`** (*Gestión de Residuos Sólidos*).[^catalogo-ejemplo][^clasificador-categorias]

## Evidencia Observada en Origen

- **Título (`dab_titulo`):** `RESIDUOS SÓLIDOS TRANSPORTADOS A LOS RELLENOS SANITARIOS "NUEVO JARDÍN DE ALPACOMA" y SAK´A CHURU, 2010-2022 (p)`.
- **Archivo (`dab_nombre_archivo`):** `3.01.01.02.08.csv`, perteneciente a la misma subsección `3.01.01.02.*` del Anuario Estadístico que las demás series de gestión de residuos sólidos clasificadas en `dab_dac_id=9` (`dab_id=48` → `3.01.01.02.03.csv`, `dab_id=57` → `3.01.01.02.06.csv`, `dab_id=56` → `3.01.01.02.07.csv`, `dab_id=60` → `3.01.01.02.09.csv`, `dab_id=58` → `3.01.01.02.10.csv`).
- **Fuente institucional (`dab_fuente`):** `Sistema de Regulación y Supervisión Municipal` (`GAMLP-SIREMU`), productora exclusiva de la categoría `9` junto con `GAMLP-SMGAER`, ausente en todos los demás registros de la categoría `4`.
- **Secuencia de carga (`dab_fecha_registro`):** `2023-11-22T13:21:52.708Z`, registrada exactamente entre `dab_id=58` (`2023-11-22T13:06:47.777Z`, categoría `9`) y `dab_id=60` (`2023-11-22T13:40:55.923Z`, categoría `9`). En contraste, los otros 8 registros de `dab_dac_id=4` (`dab_id` `22`–`25` y `33`–`36`) corresponden íntegramente a catastro y permisos de construcción (`3.03.01.01.*`), registrados en septiembre de 2023 por la Secretaría Municipal de Planificación.

## Criterio de Tratamiento Analítico

1. **Preservación en extracción:** El pipeline ETL y los archivos crudos conservan el valor original `dab_dac_id=4` sin mutar los metadatos publicados por el GAMLP.
2. **Reclasificación explícita en consumo:** En tableros, conteos temáticos o filtros analíticos sobre *Catastro y Administración Territorial* (`4`) y *Gestión de Residuos Sólidos* (`9`), se debe documentar y aplicar explícitamente la reasignación `dab_id=59 → categoria_tematica='9'` para evitar distorsiones de inventario (8 series en categoría `4` y 7 series en categoría `9`).

[^catalogo-ejemplo]: Registro `dab_id=59` y registros vecinos `dab_id` `48`, `56`–`60` en `examples/response.json`.
[^clasificador-categorias]: Lista controlada de códigos `dab_dac_id` (`classifications/categorias-tematicas.csv`).
