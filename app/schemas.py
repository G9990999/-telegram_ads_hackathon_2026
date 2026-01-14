# app/schemas.py
from pydantic import BaseModel
from datetime import date


class PredictRequest(BaseModel):
    cpm: float
    channel_name: str
    date: date


class PredictResponse(BaseModel):
    views: float
