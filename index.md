---
okf_version: "0.3"
title: "Datos Abiertos — Anuario Estadístico Municipal de La Paz (GAMLP)"
description: "Catálogo ODKN v0.4 sobre OKF v0.3 del Anuario Estadístico Municipal de La Paz y su pipeline automatizado de extracción y publicación."
license: "CC-BY-4.0"
x-odkn:
  base_uri: https://andres-chirinos.github.io/datos-abiertos-lapaz/
  tlp_ceiling: TLP:CLEAR
  trust_policy: gradual
  prefixes:
    dct: http://purl.org/dc/terms/
    dcat: http://www.w3.org/ns/dcat#
    skos: http://www.w3.org/2004/02/skos/core#
    gamlp: https://sitservicios.lapaz.bo/portal-estadistico/
    kaggle: https://www.kaggle.com/datasets/
    wd: https://www.wikidata.org/wiki/
  type_map:
    Classification: data
    Crosswalk: data
---

# Datos Abiertos — Anuario Estadístico Municipal de La Paz (GAMLP)

Repositorio estructurado conforme a **Open Knowledge Format (OKF v0.3)** y **Open Data Knowledge Network (ODKN v0.4)** para el catálogo de datos abiertos del Anuario Estadístico Municipal del Gobierno Autónomo Municipal de La Paz (GAMLP).

## Datasets
* [Índice de Datasets](datasets/index.md) - Catálogo maestro del Anuario Estadístico (60 series activas) e inventario tabular de series CSV con contratos Frictionless 2.0 y ODCS v3.2.0.

## Clasificaciones y Correspondencias
* [Clasificaciones](classifications/index.md) - Listas controladas de categorías temáticas (`dab_dac_id` 1–9) y fuentes institucionales productoras (`GAMLP`, `INE`, `UDAPE`).
* [Correspondencias (Crosswalks)](crosswalks/index.md) - Tabla de normalización de cadenas crudas `dab_fuente` hacia códigos institucionales canónicos con pesos de coautoría verificables.

## Variables
* [Variables (Contract-First DRY)](variables/index.md) - Definiciones semánticas selectivas (`dab_dac_id`, `dab_fuente`, `dab_nombre_archivo`) enlazadas determinísticamente a `datasets/datapackage.yaml`.

## Conceptos y Servicios
* [Conceptos](concepts/index.md) - Glosario SKOS del dominio del Anuario Estadístico Municipal de La Paz.
* [Servicios](services/index.md) - Contrato OpenAPI 3.1.0 del proxy HTTP del Portal Estadístico Municipal de La Paz.

## Computaciones y Reglas
* [Computaciones Atestadas](computations/index.md) - Pipeline reproducible de extracción, cálculo SHA-256 y publicación en Kaggle.
* [Reglas Normativas y Metodológicas](rules/index.md) - Reglas documentadas de normalización de fuentes y anomalía de clasificación (`dab_id=59`).

## Referencia y Registro
* [README](README.md) - Guía operativa del repositorio, pipeline ETL y comandos de validación ODKN.
* [Registro de cambios](log.md) - Historial cronológico de cambios del bundle y del pipeline.
