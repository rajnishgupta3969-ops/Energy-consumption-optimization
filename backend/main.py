from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from pathlib import Path

from backend.ml.forecast import forecast_next_days
from backend.services.analytics import summary, anomalies, recommendations
from backend.services.advisor import answer_question

app = FastAPI(title="Energy Optimization API", version="1.0.0")

DATA = Path(__file__).resolve().parent / "data" / "energy.csv"

class Question(BaseModel):
    question: str

@app.get("/health")
def health():
    return {"status": "ok", "service": "energy-optimization"}

@app.get("/summary")
def get_summary():
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    return summary(df)

@app.get("/forecast")
def get_forecast(days: int = 7):
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    return forecast_next_days(df, days)

@app.get("/anomalies")
def get_anomalies():
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    return anomalies(df)

@app.get("/recommendations")
def get_recommendations():
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    return recommendations(df)

@app.post("/ai/ask")
def ai_ask(payload: Question):
    df = pd.read_csv(DATA, parse_dates=["timestamp"])
    return {"answer": answer_question(payload.question, df)}
