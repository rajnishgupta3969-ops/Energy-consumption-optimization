# AI-Powered Energy Consumption Optimization System

A portfolio-ready starter project that forecasts electricity consumption, detects anomalies, estimates cost, and generates optimization recommendations.

## Stack
- Backend: FastAPI + SQLite
- ML: scikit-learn Random Forest
- Frontend: Streamlit
- Data: CSV
- AI layer: rule-based advisor with an optional LLM integration point

## Run

### 1. Create environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start backend
```bash
uvicorn backend.main:app --reload
```

Backend: http://127.0.0.1:8000/docs

### 4. Start dashboard in another terminal
```bash
streamlit run frontend/app.py
```

Dashboard: http://localhost:8501

## API
- GET /health
- GET /summary
- GET /forecast
- GET /anomalies
- GET /recommendations
- POST /ai/ask
