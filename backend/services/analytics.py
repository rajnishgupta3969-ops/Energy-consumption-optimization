import pandas as pd
import numpy as np

def summary(df):
    total = float(df["consumption_kwh"].sum())
    avg = float(df["consumption_kwh"].mean())
    cost = float((df["consumption_kwh"] * df["price_per_kwh"]).sum())
    peak = df.groupby(df["timestamp"].dt.hour)["consumption_kwh"].mean().idxmax()
    return {
        "total_kwh": round(total, 2),
        "average_kwh": round(avg, 2),
        "estimated_cost": round(cost, 2),
        "peak_hour": int(peak),
        "records": len(df)
    }

def anomalies(df):
    threshold = df["consumption_kwh"].mean() + 2 * df["consumption_kwh"].std()
    out = df[df["consumption_kwh"] > threshold].copy()
    return [
        {
            "timestamp": str(r.timestamp),
            "consumption_kwh": round(float(r.consumption_kwh), 2),
            "threshold": round(float(threshold), 2)
        }
        for r in out.itertuples()
    ]

def recommendations(df):
    s = summary(df)
    peak = s["peak_hour"]
    peak_mean = df[df["timestamp"].dt.hour == peak]["consumption_kwh"].mean()
    overall = df["consumption_kwh"].mean()
    saving_kwh = max(0, (peak_mean - overall) * 0.25 * 30)
    price = df["price_per_kwh"].mean()

    return [
        {
            "priority": "HIGH",
            "title": "Reduce peak-hour usage",
            "reason": f"Peak average usage is {peak_mean:.2f} kWh around {peak}:00.",
            "action": f"Shift flexible loads away from {peak}:00–{(peak+2)%24}:00.",
            "estimated_monthly_saving_inr": round(saving_kwh * price, 2)
        },
        {
            "priority": "MEDIUM",
            "title": "Optimize high-power appliances",
            "reason": "High consumption periods can be reduced by scheduling flexible appliances.",
            "action": "Run washing machines, water heaters and similar loads during lower-demand hours.",
            "estimated_monthly_saving_inr": round(s["estimated_cost"] * 0.05, 2)
        },
        {
            "priority": "LOW",
            "title": "Monitor abnormal spikes",
            "reason": "Automatic anomaly detection identifies unusually high readings.",
            "action": "Inspect appliances or equipment when a spike appears.",
            "estimated_monthly_saving_inr": round(s["estimated_cost"] * 0.02, 2)
        }
    ]
