from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from datetime import datetime

app = FastAPI(title="Retail Forecast API")

forecast_df = pd.read_csv("state_8_week_forecasts.csv")
forecast_df["Date"] = pd.to_datetime(forecast_df["Date"])

summary_df = pd.read_csv("best_model_summary.csv")

class ForecastRequest(BaseModel):
    state: str
    horizon: int = 8

@app.get("/")
def home():
    return {
        "message": "Retail Forecast API is running",
        "endpoints": ["/states", "/forecast", "/health", "/model-summary/{state}"]
    }

@app.get("/health")
def health():
    return {
        "status": "ok",
        "forecast_rows": int(len(forecast_df)),
        "summary_rows": int(len(summary_df)),
        "state_count": int(forecast_df["State"].nunique()),
        "generated_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    }

@app.get("/states")
def get_states():
    return {
        "states": sorted(forecast_df["State"].dropna().unique().tolist())
    }

@app.get("/model-summary/{state}")
def model_summary(state: str):
    row = summary_df[summary_df["State"].str.lower() == state.lower()]

    if row.empty:
        raise HTTPException(status_code=404, detail=f"No summary found for state: {state}")

    row = row.iloc[0]

    return {
        "state": row["State"],
        "best_model": row["Best_Model"],
        "validation_mae": float(row["Validation_MAE"]),
        "validation_rmse": float(row["Validation_RMSE"]),
        "validation_window_weeks": int(row["Validation_Window_Weeks"]) if "Validation_Window_Weeks" in row.index else 8,
        "last_train_date": None if "Last_Train_Date" not in row.index else row["Last_Train_Date"]
    }

@app.post("/forecast")
def get_forecast(request: ForecastRequest):
    state = request.state.strip()
    horizon = request.horizon

    if horizon < 1 or horizon > 8:
        raise HTTPException(status_code=400, detail="Horizon must be between 1 and 8")

    state_forecast = forecast_df[forecast_df["State"].str.lower() == state.lower()].copy()

    if state_forecast.empty:
        raise HTTPException(status_code=404, detail=f"No forecast found for state: {state}")

    state_forecast = state_forecast.sort_values("Date").head(horizon)

    model_info = summary_df[summary_df["State"].str.lower() == state.lower()]

    if model_info.empty:
        best_model = None
        validation_mae = None
        validation_rmse = None
        last_train_date = None
    else:
        model_info = model_info.iloc[0]
        best_model = model_info["Best_Model"]
        validation_mae = float(model_info["Validation_MAE"])
        validation_rmse = float(model_info["Validation_RMSE"])
        last_train_date = model_info["Last_Train_Date"] if "Last_Train_Date" in model_info.index else None

    return {
        "state": state,
        "horizon": horizon,
        "best_model": best_model,
        "validation_mae": validation_mae,
        "validation_rmse": validation_rmse,
        "last_train_date": last_train_date,
        "available_horizon": 8,
        "generated_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC"),
        "forecast": [
            {
                "date": row["Date"].strftime("%Y-%m-%d"),
                "forecast_total": float(row["Forecast_Total"]),
                "model": row["Model"]
            }
            for _, row in state_forecast.iterrows()
        ]
    }