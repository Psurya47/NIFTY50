
import os
from pathlib import Path

import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query

app = FastAPI(
    title="NIFTY 50 Stock Analysis API",
    description="API built around the feature engineering workflow from the NIFTY50 Jupyter notebooks.",
    version="1.0.0",
)

DATA_FILE = Path(os.getenv("NIFTY50_DATA_FILE", "NIFTY50_Cleaned_Data.csv"))

FEATURE_COLUMNS = [
    "Daily_return %",
    "Intraday Return",
    "High_low",
    "High_low %",
    "Gap Up/Down",
    "Gap %",
    "SMA_20",
    "SMA_50",
    "SMA_100",
    "SMA_200",
    "EMA_20",
    "EMA_50",
    "EMA_100",
    "EMA_200",
]


def load_data() -> pd.DataFrame:
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Data file not found: {DATA_FILE}. "
            "Set NIFTY50_DATA_FILE to your cleaned CSV path."
        )

    df = pd.read_csv(DATA_FILE, low_memory=False)

    # Match the notebook's final schema where possible.
    if "Date" not in df.columns or "Symbol" not in df.columns or "Close" not in df.columns:
        raise ValueError("CSV must contain at least Date, Symbol and Close columns.")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date", "Symbol", "Close"]).copy()

    # Sort before time-series calculations.
    df = df.sort_values(["Symbol", "Date"]).reset_index(drop=True)

    # Date features used in the notebook.
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Quarter"] = df["Date"].dt.quarter

    # Price-based features used in the notebook.
    if "Prev Close" in df.columns:
        df["Daily_return %"] = (
            (df["Close"] - df["Prev Close"]) / df["Prev Close"] * 100
        )
        df["Gap Up/Down"] = df["Open"] - df["Prev Close"]
        df["Gap %"] = (
            (df["Open"] - df["Prev Close"]) / df["Prev Close"] * 100
        )

    df["Intraday Return"] = (df["Close"] - df["Open"]) / df["Open"] * 100
    df["High_low"] = df["High"] - df["Low"]
    df["High_low %"] = (df["High"] - df["Low"]) / df["Open"] * 100

    # Moving averages: calculated independently for each stock,
    # matching the notebook's groupby(Symbol) approach.
    grouped_close = df.groupby("Symbol")["Close"]

    for window in [20, 50, 100, 200]:
        df[f"SMA_{window}"] = grouped_close.transform(
            lambda x, w=window: x.rolling(window=w).mean()
        )

    for span in [20, 50, 100, 200]:
        df[f"EMA_{span}"] = grouped_close.transform(
            lambda x, s=span: x.ewm(span=s, adjust=False).mean()
        )

    # Notebook rounds engineered columns to 2 decimals.
    existing_features = [c for c in FEATURE_COLUMNS if c in df.columns]
    df[existing_features] = df[existing_features].round(2)

    return df

def clean_for_json(df: pd.DataFrame) -> list[dict]:
    result = df.copy()

    # Convert Date to string if present
    if "Date" in result.columns:
        result["Date"] = pd.to_datetime(
            result["Date"], errors="coerce"
        ).dt.strftime("%Y-%m-%d")

    # Replace infinity values with NaN
    result = result.replace([np.inf, -np.inf], np.nan)

    # Convert to object so NaN can become None
    result = result.astype(object)

    # Replace all missing values with None
    result = result.where(pd.notna(result), None)

    return result.to_dict(orient="records")


@app.get("/")
def root():
    return {
        "message": "NIFTY 50 Stock Analysis API",
        "docs": "/docs",
        "endpoints": [
            "/health",
            "/stocks",
            "/stock/{symbol}/latest",
            "/stock/{symbol}/history",
            "/stock/{symbol}/features",
            "/top/gap-ups",
            "/top/gap-downs",
        ],
    }


@app.get("/health")
def health():
    try:
        df = load_data()
        return {
            "status": "healthy",
            "rows": int(len(df)),
            "stocks": int(df["Symbol"].nunique()),
            "data_file": str(DATA_FILE),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/stocks")
def stocks():
    df = load_data()
    stocks_df = (
        df[["Symbol", "Company Name", "Industry"]]
        .drop_duplicates("Symbol")
        .sort_values("Symbol")
    )
    return clean_for_json(stocks_df)


@app.get("/stock/{symbol}/latest")
def latest_stock(symbol: str):
    df = load_data()
    stock = df[df["Symbol"].str.upper() == symbol.upper()].copy()

    if stock.empty:
        raise HTTPException(status_code=404, detail=f"Stock '{symbol}' not found.")

    row = stock.sort_values("Date").tail(1)
    return clean_for_json(row)[0]


@app.get("/stock/{symbol}/history")
def stock_history(
    symbol: str,
    start_date: str | None = Query(default=None, description="YYYY-MM-DD"),
    end_date: str | None = Query(default=None, description="YYYY-MM-DD"),
    limit: int = Query(default=100, ge=1, le=5000),
):
    df = load_data()
    stock = df[df["Symbol"].str.upper() == symbol.upper()].copy()

    if stock.empty:
        raise HTTPException(status_code=404, detail=f"Stock '{symbol}' not found.")

    if start_date:
        stock = stock[stock["Date"] >= pd.to_datetime(start_date)]
    if end_date:
        stock = stock[stock["Date"] <= pd.to_datetime(end_date)]

    stock = stock.sort_values("Date").tail(limit)
    return clean_for_json(stock)


@app.get("/stock/{symbol}/features")
def stock_features(
    symbol: str,
    limit: int = Query(default=100, ge=1, le=5000),
):
    df = load_data()
    stock = df[df["Symbol"].str.upper() == symbol.upper()].copy()

    if stock.empty:
        raise HTTPException(status_code=404, detail=f"Stock '{symbol}' not found.")

    columns = [
        "Date", "Symbol", "Close",
        "Daily_return %", "Intraday Return",
        "High_low", "High_low %", "Gap Up/Down", "Gap %",
        "SMA_20", "SMA_50", "SMA_100", "SMA_200",
        "EMA_20", "EMA_50", "EMA_100", "EMA_200",
    ]
    columns = [c for c in columns if c in stock.columns]
    stock = stock.sort_values("Date").tail(limit)[columns]
    return clean_for_json(stock)


@app.get("/top/gap-ups")
def top_gap_ups(limit: int = 10):
    df = load_data()

    result = (
        df[
            df["Gap %"].notna() &
            (df["Gap %"] <= 20)
        ]
        .nlargest(limit, "Gap %")
    )

    return clean_for_json(result)


@app.get("/top/gap-downs")
def top_gap_downs(limit: int = 10):
    df = load_data()

    result = (
        df[
            df["Gap %"].notna() &
            (df["Gap %"] >= -20)
        ]
        .nsmallest(limit, "Gap %")
    )

    return clean_for_json(result)
