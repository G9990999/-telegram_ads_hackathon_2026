
"""
загружаем готовый pipeline (препроцессинг + модель), сохранённый через joblib;
определяем эндпоинт /predict с входом PredictRequest;
при инференсе собираем датафрейм с одним наблюдением.
"""
# app/main.py
from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from app.schemas import PredictRequest, PredictResponse
import pandas as pd
import joblib
import os

MODEL_PATH = os.path.join("models", "model.joblib")
model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        model = None
    yield


app = FastAPI(
    title="Telegram Ads Reach Prediction API",
    version="1.0.0",
    lifespan=lifespan
)


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="Model is not loaded")

    df = pd.DataFrame([{
        "CPM": request.cpm,
        "CHANNEL_NAME": request.channel_name,
        "DATE": pd.to_datetime(request.date)
    }])

    try:
        pred = model.predict(df)[0]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return PredictResponse(views=float(pred))
