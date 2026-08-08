# NIFTY50 <img width="1200" height="720" alt="image" src="https://github.com/user-attachments/assets/6fd937a2-835c-4d78-b4f3-543b17c5f1af" />


## 🚀 Project Overview

This project analyzes historical price and trading data of NIFTY 50 companies from **January 2000 to April 2021**.

The objective is to transform raw stock market data into meaningful business insights by applying data preprocessing, feature engineering, and analytical techniques.

---

## 📂 Dataset

* **Market:** National Stock Exchange (NSE), India
* **Companies:** NIFTY 50 Constituents
* **Period:** January 2000 – April 2021
* **Records:** ~235,000+
* **Source:** Kaggle (Historical NSE NIFTY 50 Dataset)

### Dataset Fields

* Date
* Symbol
* Series
* Previous Close
* Open
* High
* Low
* Last
* Close
* VWAP
* Volume
* Turnover
* Trades
* Deliverable Volume
* Deliverable %
* Company Name
* Industry
* ISIN Code

---

# 🛠 Tools & Technologies

* Python
* Pandas
* NumPy
* Jupyter Notebook
* Power BI
* Git
* GitHub

---

# 📊 Project Workflow

### 1. Data Cleaning

* Removed duplicate records
* Converted data types
* Standardized date format
* Cleaned missing values
* Converted turnover into Crores
* Standardized company information

---

### 2. Feature Engineering

Created financial indicators including:

* Daily Return %
* Intraday Return %
* Price Change
* High-Low Range
* High-Low %
* Moving Averages
* Rolling Volume
* Volume Ratio
* Volatility
* Monthly & Yearly Features
* Quarter
* Weekday
* Rolling Statistics

---

### 3. Exploratory Data Analysis

The project answers several business questions such as:

* Which stock generated the highest return?
* Which company had the highest trading volume?
* Which industry performed the best?
* Which stocks were the most volatile?
* Which months historically produced the best returns?
* Which companies consistently generated high liquidity?
* How did stock prices evolve over the last two decades?

---

### 4. Visualization

The Power BI dashboard includes:

* Executive Summary
* Stock Performance
* Industry Comparison
* Volume Analysis
* Risk & Volatility
* Time-Series Trends

---

# 📈 Key Metrics Calculated

* Daily Return
* Intraday Return
* Moving Average (5, 20, 50, 200 Days)
* Volume Analysis
* Turnover Analysis
* Volatility
* Price Range
* Rolling Average
* Growth Rate

---

# 📁 Project Structure

```text
NIFTY50-Stock-Analysis/
│
├── data/
│   ├── raw/
│   ├── cleaned/
│
├── notebooks/
│   ├── 01_Data_Cleaning.ipynb
│   ├── 02_Feature_Engineering.ipynb
│   ├── 03_Exploratory_Data_Analysis.ipynb
│
├── dashboard/
│   ├── NIFTY50_Analysis.pbix
│
├── images/
│
├── README.md
├── requirements.txt
└── LICENSE
```

---

# 📌 Skills Demonstrated

### Data Preparation

* Data Cleaning
* Data Transformation
* Missing Value Handling
* Duplicate Removal
* Data Validation

### Python

* Pandas
* NumPy
* Datetime Operations
* GroupBy
* Merge & Join
* Rolling Window Functions

### Analytics

* Exploratory Data Analysis
* Time Series Analysis
* Financial Data Analysis
* Trend Analysis
* Volatility Analysis
* Liquidity Analysis

### Visualization

* Power BI Dashboard Design
* KPI Reporting
* Business Storytelling

---

# 📷 Dashboard Preview

> Dashboard screenshots will be added after development.

---

# 🎯 Learning Outcomes

Through this project I gained hands-on experience in:

* Cleaning large financial datasets
* Engineering analytical features
* Performing stock market analysis using Python
* Building business-focused dashboards
* Applying time-series analysis techniques
* Presenting insights using Power BI

---

# 🔮 Future Enhancements

* Extend the dataset beyond 2021
* Add technical indicators (RSI, MACD, Bollinger Bands)
* Include market capitalization data
* Compare NIFTY 50 with benchmark indices
* Build stock return prediction models
* Add sector-wise performance dashboards

---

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

# 👨‍💻 Author

**Surya Prakash Singh**

* Python
* SQL
* Power BI
* Excel
* Data Analytics
* Business Analytics
