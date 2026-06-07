# ============================================================
#   WalkWise — FastAPI Server (Cloud Version)
#   This version works on Render.com (permanent free hosting)
# ============================================================

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd
import warnings
import os
warnings.filterwarnings('ignore')

# ── Create the app ───────────────────────────────────────────
app = FastAPI(
    title       = "WalkWise Posture API",
    description = "Send foot sensor data → get flat foot prediction",
    version     = "1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins  = ["*"],
    allow_methods  = ["*"],
    allow_headers  = ["*"],
)

# ── Load model at startup ────────────────────────────────────
print("Loading WalkWise model...")
model        = joblib.load("walkwise_hybrid_model.pkl")
scaler       = joblib.load("walkwise_scaler.pkl")
le_foot      = joblib.load("le_foot.pkl")
le_target    = joblib.load("le_target.pkl")
feature_cols = joblib.load("feature_cols.pkl")
print("✅ Model loaded! API is ready.")

# ── Sensor data structure ────────────────────────────────────
class SensorReading(BaseModel):
    Piezo_1_hits: int   = 0
    Piezo_1_mean: float = 0.0
    Piezo_2_hits: int   = 0
    Piezo_2_mean: float = 0.0
    Piezo_3_hits: int   = 0
    Piezo_3_mean: float = 0.0
    Piezo_4_hits: int   = 0
    Piezo_4_mean: float = 0.0
    Piezo_5_hits: int   = 0
    Piezo_5_mean: float = 0.0
    toe_ratio: float    = 0.11
    Force_1_mean:          float = 0.0
    Force_1_max:           float = 0.0
    Force_1_std:           float = 0.0
    Force_1_nonzero_count: int   = 0
    Force_2_mean:          float = 0.0
    Force_2_max:           float = 0.0
    Force_2_std:           float = 0.0
    Force_2_nonzero_count: int   = 0
    Force_3_mean:          float = 0.0
    Force_3_max:           float = 0.0
    Force_3_std:           float = 0.0
    Force_3_nonzero_count: int   = 0
    Force_4_mean:          float = 0.0
    Force_4_max:           float = 0.0
    Force_4_std:           float = 0.0
    Force_4_nonzero_count: int   = 0
    force_zero_ratio:     float = 0.0
    force_overall_std:    float = 0.0
    missing_sensor_count: int   = 0
    force_imbalance:      float = 0.0
    gait_score: int   = 1
    age:        int   = 30
    foot:       str   = "left"

# ── Routes ───────────────────────────────────────────────────
@app.get("/")
def home():
    return {
        "message": "WalkWise Posture API is running 24/7!",
        "status":  "online",
        "docs":    "Visit /docs to test the API",
        "predict": "POST to /predict with sensor data",
    }

@app.get("/health")
def health():
    # This endpoint is pinged every 10 min to keep server alive
    return {"status": "healthy", "model": "walkwise_hybrid"}

@app.post("/predict")
def predict(data: SensorReading):
    row = data.dict()
    foot_value      = row.pop("foot")
    row["foot_enc"] = int(le_foot.transform([foot_value])[0])
    df       = pd.DataFrame([row])[feature_cols]
    X_scaled = scaler.transform(df)
    prob     = model.predict_proba(X_scaled)[0][1]
    pred     = int(prob >= 0.5)
    label    = le_target.inverse_transform([pred])[0]
    conf     = round(float(max(prob, 1 - prob)) * 100, 1)
    return {
        "result":     "Flat Foot Detected" if label == "yes" else "Correct Posture",
        "flat_foot":  label,
        "confidence": conf,
        "status":     "alert" if label == "yes" else "ok",
        "message":    "Please consult a physiotherapist" if label == "yes"
                      else "Your posture looks good!",
    }