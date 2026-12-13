---
type: Rule
title: "Regla de Normalización de Fuentes Institucionales (dab_fuente)"
description: "Regla metodológica para normalizar las 33 variantes textuales crudas de dab_fuente en examples/response.json hacia los códigos canónicos institucionales y asignar pesos 0.50/0.50 a series coautoradas."
tags:
  - regla
  - normalizacion
  - fuentes-institucionales
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: catalogo-ejemplo
    resource: "/examples/response.json"
    title: "Captura del catálogo JSON del Anuario Estadístico Municipal (60 series)"
  - id: clasificador-fuentes
    resource: "/classifications/fuentes-institucionales.md"
    title: "Clasificación de Fuentes Institucionales del Anuario Estadístico de La Paz"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
---

# Regla de Normalización de Fuentes Institucionales (`dab_fuente`)

En el catálogo original del Anuario Estadístico Municipal (`examples/response.json`), el campo textual `dab_fuente` contiene **33 cadenas distintas** para 60 series debido a espacios sobrantes, prefijos editoriales, variaciones ortográficas, menciones de subdirecciones o bases de datos internas y registros coautorados por dos instituciones.[^catalogo-ejemplo]

Esta regla define la transformación determinística hacia los códigos canónicos del clasificador [Fuentes Institucionales del Anuario Estadístico](../classifications/fuentes-institucionales.md)[^clasificador-fuentes], materializada en [Crosswalk de Normalización de Fuentes Institucionales](../crosswalks/fuentes-normalizacion.md).

## Pasos de Normalización Determinística

1. **Recorte de espacios en extremos (`str.strip()`):** Eliminar espacios en blanco iniciales y finales antes de consultar `source_code` en el crosswalk. Este paso resuelve 3 variantes crudas con espacios marginales:
   - `dab_id=30`: espacio inicial en `" Secretaría Municipal de Gestión Integral de Riesgos - Laboratorio de Suelos y Materiales"`.
   - `dab_id=25`: espacio final en `"Secretaría Municipal de Planificación  - Dirección de Política Urbana y Territorial - Base de datos SITV2 "`.
   - `dab_id=32`: espacio final en `"Secretaría Municipal de Planificación - Dirección de Administración y Control Territorial "`, que colapsa sobre la misma clave que `dab_id` `33`–`36` y reduce las 33 variantes crudas a **32 claves `source_code` únicas**.
2. **Eliminación del prefijo editorial `"Fuente: "`:** Retirar el prefijo literal `"Fuente: "` observado en `dab_id=56` (`"Fuente: Sistema de Regulación y Supervisión Municipal"` → `GAMLP-SIREMU`).
3. **Normalización de espacios internos, guiones y tildes:** Colapsar espacios múltiples internos (p. ej., doble espacio antes del guion en `dab_id=25`), equiparar semirrayas `–` (`dab_id=4`, `dab_id=42`) con guiones `-` y corregir omisiones de tilde (`"Secretaria Municipal de Planificación"` en `dab_id=2` → `GAMLP-SMP`).
4. **Agregación jerárquica de subdirecciones, laboratorios y encuestas:** Mapear menciones de direcciones, laboratorios, sistemas informáticos o encuestas (como `Dirección de Turismo`, `Dirección de Mantenimiento`, `Base de Datos SIGAE`, `Base de datos SIT V2 - SERCAT V2`, `Encuesta Municipal SISMA`, `Plan Integral de Barrios` o `Laboratorio de Suelos y Materiales`) hacia la secretaría municipal o entidad descentralizada matriz correspondiente (`GAMLP-*`).
5. **Reparto equitativo de coautoría (`M:N`, `0.50` / `0.50`):** Para las 5 cadenas conjuntas que acreditan explícitamente dos instituciones productoras, el crosswalk emite dos filas con cardinalidad `M:N` y peso `0.50` cada una (suma exacta `1.00`):
   - `INE` (`0.50`) + `GAMLP-SMP` (`0.50`): `dab_id=3`, `dab_id=4` y `dab_id=8`.
   - `INE` (`0.50`) + `UDAPE` (`0.50`): `dab_id=5` y `dab_id=6`.

## Restricción sobre Medidas No Aditivas

Los pesos `0.50` / `0.50` en filas `M:N` aplican exclusivamente a **conteos aditivos** (por ejemplo, número de series producidas por institución en inventarios del catálogo). Queda prohibido multiplicar tasas, índices o promedios de las series subyacentes por estos pesos.

[^catalogo-ejemplo]: Captura JSON de referencia (`examples/response.json`) con 60 registros y 33 variantes crudas de `dab_fuente`.
[^clasificador-fuentes]: Catálogo tabular canónico de productores institucionales (`classifications/fuentes-institucionales.csv`).
