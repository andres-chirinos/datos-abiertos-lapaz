---
type: Concept
title: "Anuario Estadístico Municipal de La Paz"
description: "Concepto taxonómico de dominio que articula las series estadísticas abiertas del Gobierno Autónomo Municipal de La Paz (GAMLP), sus categorías temáticas y entidades productoras."
tags:
  - concepto
  - lapaz
  - anuario-estadistico
  - "TLP:CLEAR"
sources:
  - id: gamlp-portal
    resource: "https://sitservicios.lapaz.bo/portal-estadistico/"
    title: "Portal Estadístico Municipal de La Paz (GAMLP)"
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  labels:
    pref_label:
      es: "Anuario Estadístico Municipal de La Paz"
      en: "Municipal Statistical Yearbook of La Paz"
    alt_label:
      es:
        - "Anuario Estadístico GAMLP"
        - "Datos Abiertos La Paz"
  relations:
    - predicate: dct:spatial
      ref: wd:Q1491
    - predicate: dcat:theme
      path: /classifications/categorias-tematicas.md
    - predicate: skos:related
      path: /classifications/fuentes-institucionales.md
---

# Anuario Estadístico Municipal de La Paz

El **Anuario Estadístico Municipal de La Paz** consolida series históricas publicadas por el Gobierno Autónomo Municipal de La Paz (GAMLP) a través de su Portal Estadístico Municipal.[^gamlp-portal]

En la captura de referencia del catálogo se observan 60 series activas de frecuencia anual distribuidas en 9 categorías temáticas y producidas por secretarías municipales, empresas municipales, subalcaldías y entidades nacionales como el INE y UDAPE.[^catalogo-ejemplo]

## Vocabularios y Clasificaciones Asociadas

- [Categorías Temáticas del Anuario Estadístico](../classifications/categorias-tematicas.md) — Lista controlada de los 9 códigos temáticos `dab_dac_id` (`1`–`9`).
- [Fuentes Institucionales del Anuario Estadístico](../classifications/fuentes-institucionales.md) — Catálogo jerárquico de entidades productoras normalizadas a partir de `dab_fuente`.

Como concepto taxonómico genérico (`type: Concept`), este nodo declara únicamente etiquetas multilingües y relaciones semánticas SKOS/DCAT; no declara contratos técnicos ni linaje operativo.

[^gamlp-portal]: Portal Estadístico Municipal del Gobierno Autónomo Municipal de La Paz.
[^catalogo-ejemplo]: Captura JSON de referencia (`examples/response.json`) con 60 registros del catálogo del Anuario Estadístico Municipal.
