import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="Energy Optimizer", page_icon="⚡", layout="wide")
st.title("⚡ AI Energy Consumption Optimizer")
st.caption("Forecast • Detect • Optimize • Save")

try:
    summary = requests.get(f"{API}/summary", timeout=5).json()
    forecast = requests.get(f"{API}/forecast?days=7", timeout=5).json()
    recs = requests.get(f"{API}/recommendations", timeout=5).json()
    anomalies = requests.get(f"{API}/anomalies", timeout=5).json()
except Exception as e:
    st.error("Backend is not running. Start it with: uvicorn backend.main:app --reload")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Consumption", f"{summary['total_kwh']} kWh")
c2.metric("Average Reading", f"{summary['average_kwh']} kWh")
c3.metric("Estimated Cost", f"₹{summary['estimated_cost']}")
c4.metric("Peak Hour", f"{summary['peak_hour']}:00")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("7-Day Consumption Forecast")
    fdf = pd.DataFrame(forecast)
    fig = px.bar(fdf, x="date", y="predicted_kwh", title="Predicted Daily Energy")
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Optimization Recommendations")
    for r in recs:
        st.markdown(f"**{r['priority']} — {r['title']}**")
        st.write(r["reason"])
        st.info(r["action"])
        st.caption(f"Estimated saving: ₹{r['estimated_monthly_saving_inr']}/month")

st.divider()
st.subheader("Detected Anomalies")
if anomalies:
    st.dataframe(pd.DataFrame(anomalies), use_container_width=True)
else:
    st.success("No abnormal readings detected.")

st.divider()
st.subheader("🤖 AI Energy Advisor")
question = st.text_input("Ask something like: Why is my peak usage high?")
if st.button("Ask AI"):
    result = requests.post(f"{API}/ai/ask", json={"question": question}, timeout=10).json()
    st.write(result["answer"])
