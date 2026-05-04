from pathlib import Path
import pickle

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "house_rf.pkl"


def load_model():
    if not MODEL_PATH.exists():
        raise RuntimeError(
            "Model file not found. Run `python housing-build-model.py` first."
        )

    with MODEL_PATH.open("rb") as model_file:
        return pickle.load(model_file)


model = load_model()

app = FastAPI(title="Housing Price Predictor API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "Housing price predictor API is running."}


@app.get("/health")
def health():
    return {"status": "ok", "model_path": str(MODEL_PATH.name)}


@app.get("/ia_estimate")
def ia_estimate(
    bedrooms: int = Query(..., ge=0, le=20),
    bathrooms: int = Query(..., ge=0, le=10),
    living_sqft: int = Query(..., ge=300, le=10000),
    lot_size: int = Query(..., ge=500, le=100000),
):
    if lot_size < living_sqft:
        raise HTTPException(
            status_code=400,
            detail="Lot size must be greater than or equal to living space.",
        )

    features = pd.DataFrame(
        [
            {
                "bedrooms": bedrooms,
                "bathrooms": bathrooms,
                "sqft_living": living_sqft,
                "sqft_lot": lot_size,
            }
        ]
    )
    prediction = model.predict(features)

    return {
        "ia_estimate": str(prediction),
        "estimate_value": round(float(prediction[0]), 2),
    }
