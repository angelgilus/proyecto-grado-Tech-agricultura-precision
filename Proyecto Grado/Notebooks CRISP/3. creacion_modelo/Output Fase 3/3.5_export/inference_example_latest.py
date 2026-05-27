# =====================================================
# Ejemplo de inferencia rápida con modelo exportado
# =====================================================
from tensorflow.keras.models import load_model
import joblib, pandas as pd

# Cargar artefactos (asegúrate de tener los archivos en el mismo directorio)
model = load_model('nn_multitask_latest.h5')
scaler = joblib.load('scaler_latest.pkl')

# Cargar entrada de ejemplo (mismas columnas definidas en features_schema_latest.json)
X = pd.read_csv('sample_input.csv')
X_scaled = scaler.transform(X)

# Predicción
y_pred = model.predict(X_scaled)
y_salud  = y_pred[0].argmax(axis=1)
y_estres = y_pred[1].argmax(axis=1)
y_nutri  = y_pred[2].argmax(axis=1)

print('Predicción Salud (0=Baja,1=Media,2=Alta)     :', y_salud)
print('Predicción Estrés (0=Alto,1=Medio,2=Bajo)    :', y_estres)
print('Predicción Nutrición (0=Baja,1=Media,2=Alta) :', y_nutri)
