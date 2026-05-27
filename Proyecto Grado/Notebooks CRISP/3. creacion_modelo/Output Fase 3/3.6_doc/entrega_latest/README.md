# Entrega Modelo Multitarea — RUN latest

Fecha de generación: 2025-10-16 02:05:17

Este paquete contiene:
- Modelo Keras (.keras) y HDF5 (.h5).
- Scaler (.pkl) y esquema de características (features_schema_latest.json).
- Script de ejemplo para inferencia (inference_example_latest.py).
- Plantilla de entrada (sample_input_template.csv).
- Figuras y métricas de entrenamiento/validación (si están disponibles).

## Instrucciones rápidas de inferencia

1) Instalar dependencias mínimas:
   pip install tensorflow joblib pandas

2) Preparar un CSV con las columnas indicadas en features_schema_latest.json.
   Puedes usar sample_input_template.csv como guía.

3) Ejecutar el script de ejemplo desde la carpeta de entrega:
   python inference_example_latest.py

El script:
- Carga nn_multitask_latest.h5 y scaler_latest.pkl.
- Aplica scaler.transform a tu sample_input.csv.
- Imprime las clases predichas para Salud, Estrés y Nutrición.

## Convenciones de etiquetas
- Salud_Level: 0=Baja, 1=Media, 2=Alta
- Estrés_Level: 0=Alto, 1=Medio, 2=Bajo
- NutriResid_Level: 0=Baja, 1=Media, 2=Alta

## Archivos incluidos
- README.md
- X_head_latest.csv
- cm_estres_latest.png
- cm_nutri_latest.png
- cm_salud_latest.png
- features_schema_latest.json
- inference_example_latest.py
- loss_curves_latest.png
- nn_multitask_latest.h5
- nn_multitask_latest.keras
- sample_input_template.csv
- scaler_latest.pkl
- train_table_full_latest.csv
- train_table_preview_latest.csv
- val_heatmap_location_latest.png
- val_heatmap_month_latest.png
- val_metrics_by_location_latest.csv
- val_metrics_by_month_latest.csv
- val_sanity_loss_latest.png
- val_sanity_shuffle_results_latest.csv
- value_counts_Estres_Level_latest.csv
- value_counts_NutriResid_Level_latest.csv
- value_counts_Salud_Level_latest.csv
- y_heads_latest.csv
