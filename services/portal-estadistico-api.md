---
type: API Endpoint
title: "API Proxy del Portal Estadístico Municipal de La Paz (GAMLP)"
description: "Endpoints HTTP proxy del Portal Estadístico del GAMLP para consultar el catálogo del Anuario Estadístico (JSON) y descargar cada serie temática en CSV."
resource: https://sitservicios.lapaz.bo/proxy2.jsp
tags:
  - api
  - servicio
  - lapaz
  - gamlp
  - "TLP:CLEAR"
status: stable
sources:
  - id: notebook-extract
    resource: "/notebooks/extract.ipynb"
    title: "Notebook de extracción ETL del Portal Estadístico del GAMLP"
  - id: openapi-contract
    resource: "/services/portal-estadistico-api.openapi.yaml"
    title: "Contrato OpenAPI 3.1.0 del proxy del Portal Estadístico"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
x-odkn:
  contracts:
    - standard: openapi/3.1.0
      path: /services/portal-estadistico-api.openapi.yaml
      sha256: e704d4d7a5d865ffb35c5d981dff6e3280aec07f4a57a8e54abc1004cd0b13f1
      format: json
  relations:
    - predicate: skos:related
      path: /concepts/anuario-estadistico-lapaz.md
---

# API Proxy del Portal Estadístico Municipal de La Paz (GAMLP)

Servicio HTTP/REST público expuesto por el Gobierno Autónomo Municipal de La Paz (GAMLP) a través del servlet proxy `https://sitservicios.lapaz.bo/proxy2.jsp`, el cual enruta consultas hacia el servicio interno `http://gmlpsr00036:8081/dato-abierto/` del [Anuario Estadístico Municipal de La Paz](../concepts/anuario-estadistico-lapaz.md).[^notebook-extract]

## Operaciones cubiertas

El contrato técnico formal reside en `./portal-estadistico-api.openapi.yaml` y modela las dos operaciones utilizadas por el pipeline de extracción:[^openapi-contract]

- **Consulta de catálogo (`POST /proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/anuario`)**: recibe un cuerpo JSON vacío (`{}`) y retorna un arreglo JSON con los 12 campos de metadatos de cada serie activa (60 registros en la captura de referencia). Alimenta [Catálogo del Anuario Estadístico Municipal de La Paz](../datasets/catalogo-anuario-estadistico.md).
- **Descarga de serie CSV (`GET /proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/download/{dab_id}&494399419`)**: descarga el contenido tabular `text/csv` asociado a un `dab_id` específico (con el sufijo fijo `&494399419` requerido por el proxy del portal). Alimenta [Series Temáticas del Anuario Estadístico Municipal de La Paz](../datasets/series-anuario-estadistico.md).

## Advertencia operativa de verificación TLS

En las ejecuciones observadas en el pipeline de extracción ([Extracción y Verificación SHA-256 del Catálogo del GAMLP](../computations/extraer-catalogo-gamlp.md)), el servidor `sitservicios.lapaz.bo` presenta una cadena de certificados TLS incompleta o no reconocida por el almacén CA por defecto de Python/OpenSSL, por lo que `notebooks/extract.ipynb` invoca `requests` con `verify=False` y suprime `InsecureRequestWarning`.[^notebook-extract] Los consumidores en producción deben validar la integridad del contenido descargado mediante hashes SHA-256 y no asumir confidencialidad de transporte mientras persista esta condición en el servidor origen.

[^notebook-extract]: Notebook `notebooks/extract.ipynb` con las llamadas reales a `proxy2.jsp` y configuración `verify=False`.
[^openapi-contract]: Especificación OpenAPI 3.1.0 en `services/portal-estadistico-api.openapi.yaml`.
