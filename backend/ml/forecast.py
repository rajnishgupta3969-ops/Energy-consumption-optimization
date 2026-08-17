import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor

FEATURES = ["hour", "day_of_week", "is_weekend", "temperature", "humidity"]

def _prepare(df):
    x = df.copy()
    x["hour"] = x["timestamp"].dt.hour
    x["day_of_week"] = x["timestamp"].dt.dayofweek
    x["is_weekend"] = (x["day_of_week"] >= 5).astype(int)
    return x

def forecast_next_days(df, days=7):
    x = _prepare(df)
    model = RandomForestRegressor(n_estimators=150, random_state=42)
    model.fit(x[FEATURES], x["consumption_kwh"])

    last = x.iloc[-1]["timestamp"]
    future = pd.date_range(last + pd.Timedelta(hours=1), periods=days * 24, freq="h")

    rows = []
    for ts in future:
        hour = ts.hour
        dow = ts.dayofweek
        rows.append({
            "timestamp": ts,
            "hour": hour,
            "day_of_week": dow,
            "is_weekend": int(dow >= 5),
            "temperature": float(x["temperature"].tail(48).mean()),
            "humidity": float(x["humidity"].tail(48).mean())
        })

    future_df = pd.DataFrame(rows)
    preds = model.predict(future_df[FEATURES])
    future_df["predicted_kwh"] = np.round(preds, 2)

    daily = future_df.assign(date=future_df["timestamp"].dt.date).groupby("date")["predicted_kwh"].sum()
    return [{"date": str(k), "predicted_kwh": round(float(v), 2)} for k, v in daily.items()]
