# Architecture

User / Smart Meter Data
        |
        v
CSV / Database
        |
        +--> Analytics
        |      +--> consumption summary
        |      +--> peak detection
        |      +--> anomaly detection
        |
        +--> ML Forecasting
        |      +--> Random Forest
        |      +--> 7-day demand forecast
        |
        +--> Optimization Engine
               +--> peak shifting
               +--> appliance scheduling
               +--> savings estimate
                       |
                       v
                 GenAI Advisor
                       |
                       v
                 Streamlit UI
