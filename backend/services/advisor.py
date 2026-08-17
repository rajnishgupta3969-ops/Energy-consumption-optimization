from backend.services.analytics import summary, recommendations

def answer_question(question, df):
    q = question.lower()
    s = summary(df)
    recs = recommendations(df)

    if "peak" in q:
        return f"Your highest average consumption occurs around {s['peak_hour']}:00. Consider shifting flexible loads outside this period."

    if "cost" in q or "bill" in q:
        return f"Estimated cost for the supplied dataset is ₹{s['estimated_cost']:.2f}. Reducing avoidable consumption during peak periods should lower the bill."

    if "save" in q or "reduce" in q or "optimize" in q:
        return "Top actions: " + " ".join(r["action"] for r in recs[:2])

    if "anomal" in q or "spike" in q:
        return "The system detects unusually high readings using a mean + 2 standard deviations threshold. Check the Anomalies section for timestamps."

    return (
        f"Current dataset summary: {s['total_kwh']:.2f} kWh total, "
        f"{s['average_kwh']:.2f} kWh average per reading, and approximately "
        f"₹{s['estimated_cost']:.2f} estimated cost. Ask about peak usage, cost, "
        f"savings, anomalies, or optimization."
    )
