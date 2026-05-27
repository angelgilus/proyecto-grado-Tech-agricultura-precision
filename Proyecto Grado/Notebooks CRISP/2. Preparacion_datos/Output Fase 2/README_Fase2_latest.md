# Resumen – Fase 2 (Preparación de datos) – run: latest

**Entradas:**
- Zips detectados: 176
- TIFFs detectados: 1760

**Procesamiento:**
- Pares (locación-fecha) procesados (con B08,B04,B11): 96
- Índices generados: NDVI y NDMI (NPY + PNG)

**Productos:**
- Estadística por imagen/índice → `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2/2.4_estadistica/estadistica_indices_latest.csv`
- Mapas categóricos NDVI/NDMI (semáforo) + proporciones → `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2/2.3_indices/classprops_latest.csv`
- Dataset final → `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2/2.5_datasets/dataset_final_latest.csv`
- Dataset enriquecido + señales → `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2/2.5_datasets/dataset_enriched_latest.csv`, `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2/2.5_datasets/signals_latest.csv`

**Notas:**
- Los mapas categóricos comunican **Salud/Nutrición (NDVI)** y **Estrés hídrico (NDMI)**.
- Todos los outputs se **sobrescriben** al usar `RUN_ID = "latest"`.

_Rutas base_
- RAW: `/content/drive/My Drive/Proyecto Grado/Locaciones raw`
- OUTPUT F2: `/content/drive/My Drive/Proyecto Grado/Notebooks CRISP/2. Preparacion_datos/Output Fase 2`
