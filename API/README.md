# NIFTY50 API

A FastAPI service built from the feature-engineering workflow in the NIFTY50 Jupyter notebooks.

## What is included

The API reproduces the notebook's main analytical features:

- Year, Month, Quarter
- Daily return %
- Intraday Return
- High-Low range and %
- Gap Up/Down and Gap %
- SMA 20/50/100/200
- EMA 20/50/100/200

The moving averages are calculated separately for each `Symbol`, as in the feature-engineering notebook.

## 1. Install

```bash
pip install -r requirements.txt
```

## 2. Put the cleaned CSV in this folder

Default filename:

```text
NIFTY50_Cleaned_Data.csv
```

Or use another file:

### Windows CMD

```cmd
set NIFTY50_DATA_FILE=C:\path\to\your\NIFTY50_Cleaned_Data.csv
```

### PowerShell

```powershell
$env:NIFTY50_DATA_FILE="C:\path\to\your\NIFTY50_Cleaned_Data.csv"
```

## 3. Start the API

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

FastAPI will generate an interactive Swagger UI.

## Main endpoints

- `GET /health`
- `GET /stocks`
- `GET /stock/RELIANCE/latest`
- `GET /stock/RELIANCE/history?limit=100`
- `GET /stock/RELIANCE/history?start_date=2020-01-01&end_date=2020-12-31`
- `GET /stock/RELIANCE/features?limit=100`
- `GET /top/gap-ups?limit=10`
- `GET /top/gap-downs?limit=10`

## Example

```text
http://127.0.0.1:8000/stock/RELIANCE/features?limit=20
```

## Portfolio architecture

```text
NIFTY50 CSV
    ↓
FastAPI
    ↓
Data validation + feature engineering
    ↓
REST endpoints
    ↓
Swagger / Power BI / Python / other clients
```
