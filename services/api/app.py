from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="MLOps Iris API", description="Une API simple pour servir le modèle RandomForest")

# Load model (supposons qu'il est monté ou copié dans /app/models/model.pkl)
try:
    model = joblib.load('/app/models/model.pkl')
except FileNotFoundError:
    model = None
    print("WARNING: Model not found at /app/models/model.pkl")

# Définition du schéma d'entrée
class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

# Initialisation du monitoring Prometheus
instrumentator = Instrumentator()
instrumentator.instrument(app).expose(app)

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API MLOps ! Aller sur /docs pour l'interface Swagger."}

@app.post("/predict")
def predict(features: IrisFeatures):
    if model is None:
        return {"error": "Le modèle n'est pas disponible."}
    
    # Transformation de la requête en DataFrame
    df = pd.DataFrame([{
        "sepal length (cm)": features.sepal_length,
        "sepal width (cm)": features.sepal_width,
        "petal length (cm)": features.petal_length,
        "petal width (cm)": features.petal_width
    }])
    
    prediction = model.predict(df)[0]
    target_names = ['setosa', 'versicolor', 'virginica']
    
    return {
        "prediction_class": int(prediction),
        "prediction_name": target_names[prediction]
    }
