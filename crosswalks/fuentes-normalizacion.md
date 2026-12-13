---
type: Crosswalk
title: "Crosswalk de Normalización de Fuentes Institucionales (dab_fuente)"
description: "Tabla independiente de correspondencia desde las 32 claves recortadas de dab_fuente (cubriendo las 33 variantes crudas de examples/response.json) hacia los códigos canónicos institucionales, con reparto ponderado M:N (0.50 / 0.50) para series coautoradas."
resource: "/crosswalks/fuentes-normalizacion.csv"
tags:
  - crosswalk
  - xkos
  - fuentes-institucionales
  - normalizacion
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: dp-crosswalk
    resource: "/crosswalks/datapackage.yaml"
    title: "Data Package del Crosswalk de Normalización de Fuentes Institucionales"
  - id: regla-fuentes
    resource: "/rules/normalizacion-fuentes-gamlp.md"
    title: "Regla de Normalización de Fuentes Institucionales (dab_fuente)"
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  metadata:
    - path: /crosswalks/datapackage.yaml
      sha256: c09244abea815d20de0a2a22a4943efffd41e88948ff8ba7681118f58e9ce37c
      standard: datapackage/2.0
  contracts:
    - path: /crosswalks/fuentes-normalizacion.schema.json
      sha256: e9523104bd3dcbf11720a00917c309b5767dce6136fa96ef01ff9c5ac0bb75a2
      standard: tableschema/2.0
  distributions:
    - path: /crosswalks/fuentes-normalizacion.csv
      sha256: 036abc2336d2e893c8b4a0160eb8da0d138350fa4a445c5d0d2deeece623e89c
      media_type: text/csv
      byte_size: 6314
  lineage:
    - relation: prov:used
      path: /classifications/fuentes-institucionales.md
      title: "Fuentes Institucionales del Anuario Estadístico de La Paz (destino canónico)"
    - relation: prov:used
      path: /examples/response.json
      title: "Captura del catálogo JSON del Anuario Estadístico Municipal (cadenas dab_fuente de origen)"
---

# Crosswalk de Normalización de Fuentes Institucionales (`dab_fuente`)

Correspondencia correctiva direccional (`source_code` recortado de `dab_fuente` → `target_code` canónico) sobre [Fuentes Institucionales del Anuario Estadístico de La Paz](../classifications/fuentes-institucionales.md), con vigencia semiabierta desde `2023-09-20`.[^dp-crosswalk][^catalogo-ejemplo]

## Estructura de Correspondencias

Las 37 filas de `fuentes-normalizacion.csv` cubren las **32 claves únicas** resultantes de aplicar recorte de espacios en extremos (`str.strip()`) a las **33 variantes crudas** de `dab_fuente` en las 60 series del catálogo, siguiendo [Regla de Normalización de Fuentes Institucionales](../rules/normalizacion-fuentes-gamlp.md):[^regla-fuentes]

- **Correspondencias `1:1` (7 filas):** Entidades con una única cadena de origen sin variantes ni coautoría (`GAMLP-EMAVIAS`, `GAMLP-EMAVERDE`, `GAMLP-SMCT`, `GAMLP-SMEDS`, `GAMLP-SMGIR`, `GAMLP-SMMSC`, `GAMLP-SUBALCALDIAS`).
- **Correspondencias `N:1` (20 filas):** Múltiples variantes textuales, subdirecciones, bases de datos internas o prefijos (`"Fuente: "`, errores de tilde o dobles espacios) que convergen a un único código canónico (`GAMLP-SIREMU`, `GAMLP-SMDE`, `GAMLP-SMGAER`, `GAMLP-SMIP`, `GAMLP-SMP`, `GAMLP-SMSD`, `INE`).
- **Correspondencias `M:N` (10 filas, 5 pares):** Cadenas coautoradas (`dab_id` `3`, `4`, `5`, `6`, `8`) divididas con peso explícito `0.50` + `0.50` = `1.00` entre `INE` y `GAMLP-SMP` (3 pares) o entre `INE` y `UDAPE` (2 pares), aplicables únicamente a conteos aditivos de series.

Al mantenerse como concepto independiente, este crosswalk corrige la heterogeneidad del campo `dab_fuente` sin alterar los archivos fuente del portal municipal.

[^dp-crosswalk]: Data Package y Table Schema de `fuentes-normalizacion.csv`.
[^regla-fuentes]: Justificación metodológica de limpieza textual, agrupación jerárquica y pesos `0.50` / `0.50`.
[^catalogo-ejemplo]: Captura JSON de referencia (`examples/response.json`) de la cual se extraen todas las variantes `dab_fuente`.
