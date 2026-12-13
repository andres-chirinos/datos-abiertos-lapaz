---
type: Attested Computation
title: "Extracción y Verificación SHA-256 del Catálogo del GAMLP"
description: "Flujo ETL reproducible en Python que consulta el proxy del Portal Estadístico del GAMLP, materializa indice.parquet y datasets/{dab_id}.csv, verifica cambios determinísticos SHA-256 y publica nuevas versiones en Kaggle."
runtime: "python"
parameters:
  - name: input_dir
    type: string
    description: "Directorio local donde se materializan indice.parquet y datasets/{dab_id}.csv (por defecto: data)."
  - name: sha_file
    type: string
    description: "Archivo de estado donde se persiste el hash SHA-256 determinístico del árbol de datos (por defecto: .repo_state/data.sha256)."
  - name: kaggle_id
    type: string
    description: "Identificador del dataset destino en Kaggle (por defecto: sociest/datos-abiertos-lapaz)."
tags:
  - computation
  - etl
  - lapaz
  - gamlp
  - kaggle
  - "TLP:CLEAR"
sources:
  - id: src-api
    resource: "/services/portal-estadistico-api.md"
    title: "API Proxy del Portal Estadístico Municipal de La Paz (GAMLP)"
  - id: src-notebook
    resource: "/notebooks/extract.ipynb"
    title: "Notebook de extracción ETL del Portal Estadístico del GAMLP"
  - id: src-sha
    resource: "/scripts/data_sha.py"
    title: "Script de cálculo determinístico SHA-256 del directorio de datos"
  - id: src-kaggle
    resource: "/scripts/upload_kaggle.py"
    title: "Script de publicación versionada del dataset en Kaggle"
generated:
  by: "antigravity/odkn-v0.4"
  at: "2026-12-13T04:45:00Z"
---

# Extracción y Verificación SHA-256 del Catálogo del GAMLP

Ejecuta el pipeline trimestral del repositorio contra [API Proxy del Portal Estadístico Municipal de La Paz](../services/portal-estadistico-api.md)[^src-api] para actualizar [Catálogo del Anuario Estadístico Municipal de La Paz](../datasets/catalogo-anuario-estadistico.md) y [Series Temáticas del Anuario Estadístico Municipal de La Paz](../datasets/series-anuario-estadistico.md):

1. **Extracción vía Papermill**: ejecuta `notebooks/extract.ipynb`, consulta `POST /proxy2.jsp?url=http://gmlpsr00036:8081/dato-abierto/anuario`, guarda el índice en `data/indice.parquet` y descarga cada serie individual `data/datasets/{dab_id}.csv`.[^src-notebook]
2. **Detección determinística de cambios**: calcula el hash SHA-256 concatenado de rutas relativas POSIX y contenido binario de `data/` mediante `scripts/data_sha.py`, comparándolo con `.repo_state/data.sha256`.[^src-sha]
3. **Publicación condicional en Kaggle**: cuando `changed=true`, publica una nueva versión en `sociest/datos-abiertos-lapaz` mediante `scripts/upload_kaggle.py` utilizando `KAGGLE_API_TOKEN` (o credenciales legacy).[^src-kaggle]

*(En este repositorio sin firma criptográfica de ejecutor, `executor` y `attester` se omiten intencionalmente; `validate.py --strict` emite únicamente el aviso informativo `I205`.)*

# Computation

```bash
set -euo pipefail

INPUT_DIR="${input_dir:-data}"
SHA_FILE="${sha_file:-.repo_state/data.sha256}"
KAGGLE_ID="${kaggle_id:-sociest/datos-abiertos-lapaz}"

mkdir -p "${INPUT_DIR}" "${INPUT_DIR}/datasets" "$(dirname "${SHA_FILE}")" output
(cd notebooks && papermill extract.ipynb ../output/extract_ejecutada.ipynb)

python scripts/data_sha.py \
  --input-dir "${INPUT_DIR}" \
  --sha-file "${SHA_FILE}"

python scripts/upload_kaggle.py \
  --input-dir "${INPUT_DIR}" \
  --kaggle-id "${KAGGLE_ID}" \
  --version-message "Automatic Upload $(date -u +%Y-%m-%d)" \
  --skip-upload
```

[^src-api]: Especificación del servicio proxy del GAMLP (`services/portal-estadistico-api.md`).
[^src-notebook]: Notebook parametrizable de extracción (`notebooks/extract.ipynb`).
[^src-sha]: Cálculo de huella determinística del árbol `data/` (`scripts/data_sha.py`).
[^src-kaggle]: Publicación versionada vía `kagglehub` (`scripts/upload_kaggle.py`).
