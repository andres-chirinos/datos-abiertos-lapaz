# Log de cambios

## 2026-12-13

- Adaptación del repositorio al formato **ODKN v0.4** sobre **OKF v0.3** (`index.md`, `log.md`, `.gitattributes`, contratos de Plano 0, grafo semántico de Plano 1 y sidecars `.odkn/` de Capas 2 y 3).
- Incorporación de validaciones automáticas en CI (`odkn validate --strict --check-crosswalk`, `odkn check-crosswalk --strict`, `odkn schema-index --check`, `odkn verify --all --min-trust discovery`).
- Eliminación del notebook duplicado `scripts/extract.ipynb` y limpieza de metadatos obsoletos en `scripts/upload_kaggle.py`.

## 2026-05-27

- Actualización del pipeline ETL trimestral a Kaggle (`sociest/datos-abiertos-lapaz`) con detección determinística de cambios mediante `.repo_state/data.sha256`.
- Fijación de versión compatible de `kagglesdk==0.1.23` con `kagglehub==1.0.1` y registro inicial del hash SHA-256 de datos.

## 2026-05-26

- Creación inicial del repositorio con notebook de extracción del Portal Estadístico GAMLP (`notebooks/extract.ipynb`), snapshot de catálogo (`examples/response.json`) y flujo base de GitHub Actions.
