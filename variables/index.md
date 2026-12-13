# Variables

* [Categoría Temática del Catálogo (`dab_dac_id`)](dab_dac_id.md) - Código entero de categoría temática (1 a 9) enlazado al clasificador oficial y a la anomalía de `dab_id=59`.
* [Entidad Fuente Productora (`dab_fuente`)](dab_fuente.md) - Cadena textual de institución productora vinculada a la clasificación canónica y crosswalk de normalización.
* [Nombre del Archivo CSV Fuente (`dab_nombre_archivo`)](dab_nombre_archivo.md) - Convención jerárquica de numeración de cuadros del Anuario Estadístico y excepción con prefijo temporal en `dab_id=4`.

## Schema Index

| Resource | Column | Type | Local Variable | Relation |
| :--- | :--- | :--- | :--- | :--- |
| `catalogo-anuario-estadistico` | `dab_anr_id` | `integer` | — | — |
| `catalogo-anuario-estadistico` | `dab_dac_id` | `integer` | — | — |
| `catalogo-anuario-estadistico` | `dab_estado` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_fecha_actualizacion` | `datetime (date-time)` | — | — |
| `catalogo-anuario-estadistico` | `dab_fecha_registro` | `datetime (date-time)` | — | — |
| `catalogo-anuario-estadistico` | `dab_frecuencia_actualizacion` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_fuente` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_id` | `integer` | — | — |
| `catalogo-anuario-estadistico` | `dab_nombre_archivo` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_resumen` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_titulo` | `string` | — | — |
| `catalogo-anuario-estadistico` | `dab_version` | `string` | — | — |
| `catalogo_anuario` | `dab_anr_id` | `integer` | — | — |
| `catalogo_anuario` | `dab_dac_id` | `integer` | [dab_dac_id.md](dab_dac_id.md) | `dct:conformsTo` -> `/classifications/categorias-tematicas.md`; `skos:exactMatch` -> `/classifications/categorias-tematicas.md` |
| `catalogo_anuario` | `dab_estado` | `string` | — | — |
| `catalogo_anuario` | `dab_fecha_actualizacion` | `datetime (date-time)` | — | — |
| `catalogo_anuario` | `dab_fecha_registro` | `datetime (date-time)` | — | — |
| `catalogo_anuario` | `dab_frecuencia_actualizacion` | `string` | — | — |
| `catalogo_anuario` | `dab_fuente` | `string` | [dab_fuente.md](dab_fuente.md) | `skos:closeMatch` -> `/classifications/fuentes-institucionales.md` |
| `catalogo_anuario` | `dab_id` | `integer` | — | — |
| `catalogo_anuario` | `dab_nombre_archivo` | `string` | [dab_nombre_archivo.md](dab_nombre_archivo.md) | — |
| `catalogo_anuario` | `dab_resumen` | `string` | — | — |
| `catalogo_anuario` | `dab_titulo` | `string` | — | — |
| `catalogo_anuario` | `dab_version` | `string` | — | — |
| `categorias-tematicas` | `code` | `string` | — | — |
| `categorias-tematicas` | `label` | `string` | — | — |
| `categorias-tematicas` | `notes` | `string` | — | — |
| `categorias-tematicas` | `parent_code` | `string` | — | — |
| `categorias-tematicas` | `valid_from` | `date` | — | — |
| `categorias-tematicas` | `valid_to` | `date` | — | — |
| `categorias_tematicas` | `code` | `string` | — | — |
| `categorias_tematicas` | `label` | `string` | — | — |
| `categorias_tematicas` | `notes` | `string` | — | — |
| `categorias_tematicas` | `parent_code` | `string` | — | — |
| `categorias_tematicas` | `valid_from` | `date` | — | — |
| `categorias_tematicas` | `valid_to` | `date` | — | — |
| `fuentes-institucionales` | `code` | `string` | — | — |
| `fuentes-institucionales` | `label` | `string` | — | — |
| `fuentes-institucionales` | `notes` | `string` | — | — |
| `fuentes-institucionales` | `parent_code` | `string` | — | — |
| `fuentes-institucionales` | `valid_from` | `date` | — | — |
| `fuentes-institucionales` | `valid_to` | `date` | — | — |
| `fuentes-normalizacion` | `cardinality` | `string` | — | — |
| `fuentes-normalizacion` | `rule_ref` | `string` | — | — |
| `fuentes-normalizacion` | `source_code` | `string` | — | — |
| `fuentes-normalizacion` | `target_code` | `string` | — | — |
| `fuentes-normalizacion` | `valid_from` | `date` | — | — |
| `fuentes-normalizacion` | `valid_to` | `date` | — | — |
| `fuentes-normalizacion` | `weight` | `number` | — | — |
| `fuentes_institucionales` | `code` | `string` | — | — |
| `fuentes_institucionales` | `label` | `string` | — | — |
| `fuentes_institucionales` | `notes` | `string` | — | — |
| `fuentes_institucionales` | `parent_code` | `string` | — | — |
| `fuentes_institucionales` | `valid_from` | `date` | — | — |
| `fuentes_institucionales` | `valid_to` | `date` | — | — |
| `fuentes_normalizacion` | `cardinality` | `string` | — | — |
| `fuentes_normalizacion` | `rule_ref` | `string` | — | — |
| `fuentes_normalizacion` | `source_code` | `string` | — | — |
| `fuentes_normalizacion` | `target_code` | `string` | — | — |
| `fuentes_normalizacion` | `valid_from` | `date` | — | — |
| `fuentes_normalizacion` | `valid_to` | `date` | — | — |
| `fuentes_normalizacion` | `weight` | `number` | — | — |
| `series-anuario-estadistico` | `dab_anr_id` | `integer` | — | — |
| `series-anuario-estadistico` | `dab_dac_id` | `integer` | — | — |
| `series-anuario-estadistico` | `dab_estado` | `string` | — | — |
| `series-anuario-estadistico` | `dab_fecha_actualizacion` | `datetime (date-time)` | — | — |
| `series-anuario-estadistico` | `dab_fecha_registro` | `datetime (date-time)` | — | — |
| `series-anuario-estadistico` | `dab_frecuencia_actualizacion` | `string` | — | — |
| `series-anuario-estadistico` | `dab_fuente` | `string` | — | — |
| `series-anuario-estadistico` | `dab_id` | `integer` | — | — |
| `series-anuario-estadistico` | `dab_nombre_archivo` | `string` | — | — |
| `series-anuario-estadistico` | `dab_resumen` | `string` | — | — |
| `series-anuario-estadistico` | `dab_titulo` | `string` | — | — |
| `series-anuario-estadistico` | `dab_version` | `string` | — | — |
| `series_anuario_inventario` | `dab_anr_id` | `integer` | — | — |
| `series_anuario_inventario` | `dab_dac_id` | `integer` | — | — |
| `series_anuario_inventario` | `dab_estado` | `string` | — | — |
| `series_anuario_inventario` | `dab_fecha_actualizacion` | `datetime (date-time)` | — | — |
| `series_anuario_inventario` | `dab_fecha_registro` | `datetime (date-time)` | — | — |
| `series_anuario_inventario` | `dab_frecuencia_actualizacion` | `string` | — | — |
| `series_anuario_inventario` | `dab_fuente` | `string` | — | — |
| `series_anuario_inventario` | `dab_id` | `integer` | — | — |
| `series_anuario_inventario` | `dab_nombre_archivo` | `string` | — | — |
| `series_anuario_inventario` | `dab_resumen` | `string` | — | — |
| `series_anuario_inventario` | `dab_titulo` | `string` | — | — |
| `series_anuario_inventario` | `dab_version` | `string` | — | — |
