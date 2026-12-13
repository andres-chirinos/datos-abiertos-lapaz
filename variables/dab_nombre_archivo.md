---
type: Variable
title: "Nombre del Archivo CSV Fuente (`dab_nombre_archivo`)"
description: "Definición semántica Contract-First del nombre de archivo publicado por el GAMLP, su convención jerárquica de cuadros del Anuario y la anomalía con prefijo de timestamp en dab_id=4."
resource: "/datasets/datapackage.yaml#catalogo_anuario/dab_nombre_archivo"
tags:
  - variable
  - archivos
  - anuario-estadistico
  - lapaz
  - "TLP:CLEAR"
sources:
  - id: contrato-dp
    resource: "/datasets/datapackage.yaml"
    title: "Data Package del Anuario Estadístico Municipal de La Paz"
  - id: snapshot-json
    resource: "/examples/response.json"
    title: "Captura JSON de referencia del catálogo del Anuario Estadístico (60 series)"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
---

# Nombre del Archivo CSV Fuente (`dab_nombre_archivo`)

Identifica el nombre del archivo CSV original publicado por el Portal Estadístico del GAMLP para cada registro de [Catálogo del Anuario Estadístico Municipal de La Paz](../datasets/catalogo-anuario-estadistico.md).[^contrato-dp]

El tipo físico (`string`, obligatorio) reside exclusivamente en `catalogo-anuario-estadistico.schema.json`. A diferencia del nombre local usado por el pipeline de extracción (`data/datasets/{dab_id}.csv`), este campo conserva la numeración editorial del cuadro dentro del Anuario Estadístico Municipal.[^snapshot-json]

## Convención jerárquica de cuadros

En 59 de las 60 series de la captura de referencia, el valor sigue el patrón jerárquico `<capítulo>.<sección>[.<subsección>...].csv` con entre 2 y 5 segmentos numéricos separados por puntos, correspondientes a los capítulos `2` (9 cuadros), `3` (50 cuadros) y `4` (1 cuadro) del Anuario Estadístico; por ejemplo, `2.01.02.csv`, `3.01.01.02.08.csv` o `4.04.csv`.[^snapshot-json]

## Anomalía con prefijo de marca temporal (`dab_id=4`)

En el registro `dab_id=4` (*TASA DE DEPENDENCIA DEMOGRÁFICA (1) SEGUN MACRODISTRITO Y DISTRITO, 1992,2001,2018*), el valor observado es `1744834843899_2.01.05.csv`.[^snapshot-json] El prefijo `1744834843899_` corresponde a la marca temporal Unix en milisegundos (`2025-04-16T20:20:43.899Z`) añadida por el gestor de cargas del portal durante la actualización registrada en `dab_fecha_actualizacion = 2025-04-16T20:22:51.782Z`. Los analizadores que extraigan el código de capítulo o cuadro del Anuario deben remover cualquier prefijo opcional `^[0-9]+_` antes de segmentar por puntos.

[^contrato-dp]: Data Package y Table Schema de `catalogo_anuario` (`datasets/datapackage.yaml`).
[^snapshot-json]: Captura JSON `examples/response.json` con los 60 nombres de archivo observados.
