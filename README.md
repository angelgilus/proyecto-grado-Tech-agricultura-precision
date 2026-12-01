# Novamite — Satellite intelligence for precision agriculture

Novamite turns free multispectral satellite imagery into crop health signals that small and mid-size farmers in Latin America can act on, without drones, sensors or agronomy teams.

This repository contains the research and modeling foundation of Novamite: data, notebooks, trained model and technical documentation, built following the CRISP-DM methodology.

## What it does

- **Ingests Sentinel-2 imagery** (bands B04, B08, B11) for each field and date. The dataset has 176 scenes and about 1,760 GeoTIFFs.
- **Computes vegetation indices:**
  - **NDVI** for crop health and nutrition
  - **NDMI** for water stress
- **Produces "traffic light" maps** that classify every pixel as healthy vegetation, stressed vegetation, bare soil or water/shadow, and as low, moderate or high water stress.
- **Predicts field condition with a multitask neural network** that outputs three levels (low / medium / high):
  - crop health
  - water stress
  - residual nutrition

  It uses 9 engineered features built from the index statistics and class proportions.
- **Grounded in field work:** imagery covers six rural sites in Colombia (including Zipaquirá) with measurements taken on site, and the approach is benchmarked against published research from Sumapaz (Colombia), Machala (Ecuador) and China.

## Repository structure

```
Proyecto Grado/
├── Locacion 1–6/            # Sentinel-2 scenes per field site
├── Locaciones raw/          # Raw downloads
├── POI Investigaciones/     # Reference sites and published research
├── Prueba en campo/         # Ground-truth field measurements
├── Notebooks CRISP/
│   ├── 2. Preparacion_datos # Index computation, QC, categorical maps, datasets
│   ├── 3. creacion_modelo   # EDA, PCA, multitask NN training and export (.keras / .h5)
│   ├── 4. evaluacion_modelo # Evaluation and correlation checks
│   └── 5. Despliegue        # Deployment package
└── Documentacion/           # Technical docs, user manual, diagrams, install & deploy guide
```

## Why it matters

Most farmers in the region can't afford drones or agronomists, yet satellites photograph their fields every few days for free. Novamite closes that gap by turning raw imagery into simple, field-level answers: is my crop healthy, is it thirsty, does it need nutrients?

## Roadmap

- [x] Research, data pipeline and multitask model
- [ ] Web geovisor to explore fields, indices and alerts over time
- [ ] Automated imagery ingestion and per-field monitoring
- [ ] Alerts delivered to farmers via WhatsApp

## Author

**Angel Gil Garcia** — Founder, Novamite · Systems Engineering, Universidad El Bosque
[github.com/angelgilus](https://github.com/angelgilus)
