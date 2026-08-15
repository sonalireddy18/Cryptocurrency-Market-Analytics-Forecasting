# CryptoPulse AI 📈

## Overview

**CryptoPulse AI** is a Streamlit-based cryptocurrency analysis dashboard that combines historical market data, sentiment analysis, technical indicators, and AI-based forecasting.

The application fetches cryptocurrency prices in USD, converts them to INR, analyzes recent cryptocurrency news using sentiment analysis, and uses Facebook Prophet to generate short-term price forecasts.

Users can select a cryptocurrency and choose a forecast horizon of **1–30 days** through an interactive dashboard.

> **Note:** The predictions are for educational and analytical purposes only and should not be considered financial advice.

---

## Output Screenshots
![Dashboard](screenshots/dashboard.png)
![statistics](screenshots/statistics.png)

---
## Features

* 📊 **Real-time cryptocurrency market data**

  * Fetches historical data using `yfinance`
  * Supports:

    * Bitcoin (BTC)
    * Ethereum (ETH)
    * Dogecoin (DOGE)
    * XRP

* 🇮🇳 **INR price conversion**

  * Automatically retrieves the USD/INR exchange rate
  * Displays cryptocurrency prices in Indian Rupees

* 📰 **News sentiment analysis**

  * Retrieves recent cryptocurrency news
  * Uses TextBlob to calculate sentiment polarity

* 📈 **Technical indicator**

  * Calculates the **20-day Simple Moving Average (SMA)**

* 🟢 **Market signal**

  * Generates:

    * Strong Buy
    * Hold
    * Strong Sell
  * Based on price relative to SMA and news sentiment

* 😨 **Fear & Greed Index**

  * Converts the sentiment score into a 0–100 scale
  * Displays the result using an interactive gauge

* 🤖 **AI price forecasting**

  * Uses Facebook Prophet
  * Allows forecasting from 1 to 30 days

* 📉 **Interactive visualizations**

  * Historical price chart
  * Predicted price chart
  * Prediction breakdown with upper and lower bounds

---

## Tech Stack

| Technology | Purpose                               |
| ---------- | ------------------------------------- |
| Python     | Core programming language             |
| Streamlit  | Interactive web dashboard             |
| yfinance   | Cryptocurrency and exchange-rate data |
| Pandas     | Data processing and manipulation      |
| Prophet    | Time-series forecasting               |
| TextBlob   | News sentiment analysis               |
| Plotly     | Interactive charts and gauges         |

---

## Architecture / How It Works

The application follows this general pipeline:

```text
User
  │
  ▼
Streamlit Dashboard
  │
  ├──────────────► Select Cryptocurrency
  │
  ├──────────────► Select Forecast Horizon
  │
  ▼
Yahoo Finance
  │
  ├── Cryptocurrency Price Data
  ├── USD/INR Exchange Rate
  └── Cryptocurrency News
  │
  ├──────────────────────┐
  ▼                      ▼
Price Analysis       Sentiment Analysis
  │                      │
  ├── Current Price      └── TextBlob
  └── 20-Day SMA              │
  │                           ▼
  └──────────────┬──── Sentiment Score
                 │
                 ▼
           Trading Signal
                 │
                 ▼
        Prophet Forecast Model
                 │
                 ▼
          Predicted Prices
                 │
                 ▼
         Streamlit Dashboard
```

### Forecasting Process

1. Retrieve approximately **2 years of historical price data**.
2. Convert USD prices to INR.
3. Prepare the data in Prophet's `ds` and `y` format.
4. Train a Prophet model.
5. Generate future dates according to the selected forecast horizon.
6. Predict future prices.
7. Display predicted prices together with lower and upper bounds.

---

## Project Structure

```text
CryptoPulse-AI/
│
├── app.py
├── README.md
└── requirements.txt
```

### `app.py`

Contains the complete Streamlit application including:

* Dashboard UI
* Market data retrieval
* USD/INR conversion
* Sentiment analysis
* SMA calculation
* Buy/Sell/Hold logic
* Prophet forecasting
* Plotly visualizations

### `requirements.txt`

Contains the Python dependencies required to run the application.

Example:

```text
streamlit
yfinance
prophet
pandas
plotly
textblob
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/CryptoPulse-AI.git
cd CryptoPulse-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser.

---

## Usage

1. Launch the Streamlit application.
2. Select a cryptocurrency from the dropdown.
3. Select the desired forecast horizon from **1–30 days**.
4. The dashboard displays:

   * Current price in INR
   * Sentiment score
   * Market signal
   * Fear & Greed Index
   * Historical and predicted prices
   * Prediction breakdown

---

## Example

For example, selecting:

```text
Cryptocurrency: BTC-USD
Forecast Horizon: 7 days
```

The dashboard processes the available Bitcoin data and produces:

```text
Current Price (INR)
        │
        ▼
20-Day SMA ───────► Trend Analysis
        │
        ▼
News ─────────────► Sentiment Analysis
        │
        ▼
  BUY / HOLD / SELL
        │
        ▼
Prophet Forecast
        │
        ▼
7-Day Price Prediction
```

The forecast table provides:

| Date        | Predicted Price | Lower Bound | Upper Bound |
| ----------- | --------------: | ----------: | ----------: |
| Future Date |         ₹XX,XXX |     ₹XX,XXX |     ₹XX,XXX |
| Future Date |         ₹XX,XXX |     ₹XX,XXX |     ₹XX,XXX |

The actual values depend on the latest market data when the application is executed.

---

## Design Decisions

### INR as the Display Currency

The application converts USD-based cryptocurrency prices into INR so that the dashboard is more useful for users viewing prices in Indian currency.

### 20-Day SMA

A 20-day Simple Moving Average was selected as a relatively simple trend indicator.

The current price is compared against the SMA to determine whether the price is currently above or below its recent average.

### Sentiment-Based Signal

The application combines two independent signals:

* Price trend relative to the 20-day SMA
* News sentiment

The logic is intentionally simple:

```text
Price > SMA + Positive Sentiment
        → STRONG BUY

Price < SMA + Negative Sentiment
        → STRONG SELL

Otherwise
        → HOLD
```

### Prophet for Forecasting

Prophet was chosen because it provides a relatively straightforward approach to time-series forecasting and produces both predicted values and uncertainty bounds.

### Streamlit

Streamlit allows the entire project to be implemented in Python while providing an interactive web interface without requiring a separate frontend framework.

---

## Challenges & Solutions

### 1. USD to INR Conversion

Cryptocurrency data from Yahoo Finance is retrieved in USD.

**Solution:**
The application separately retrieves the USD/INR exchange rate and multiplies the cryptocurrency price columns by the conversion rate.

### 2. Missing Market Data

External market data may occasionally be unavailable.

**Solution:**
The application checks whether the downloaded dataset is empty before continuing and displays an error message when data cannot be retrieved.

### 3. Different DataFrame Structures

`yfinance` data can sometimes contain MultiIndex columns.

**Solution:**
The application checks for MultiIndex columns and simplifies them before processing the data.

### 4. News Availability

News data may be unavailable or contain no usable titles.

**Solution:**
The sentiment calculation falls back to a neutral sentiment score when news is unavailable.

### 5. Forecast Data Preparation

Prophet expects columns named `ds` and `y`.

**Solution:**
The historical `Date` and `Close` columns are renamed before training the model.

---

## Testing & Benchmarking

The application can be tested using different cryptocurrencies and forecast horizons.

### Functional Testing

Test cases include:

* Selecting each supported cryptocurrency
* Selecting different forecast horizons
* Verifying INR conversion
* Checking sentiment calculation
* Checking SMA calculation
* Verifying Buy/Hold/Sell signal generation
* Verifying Prophet forecast generation
* Checking the prediction breakdown table

### Example Test Matrix

| Test               | Expected Result             |
| ------------------ | --------------------------- |
| Select BTC         | BTC data displayed          |
| Select ETH         | ETH data displayed          |
| Select DOGE        | DOGE data displayed         |
| Select XRP         | XRP data displayed          |
| Forecast = 1 day   | 1-day prediction generated  |
| Forecast = 30 days | 30-day prediction generated |
| No news available  | Neutral sentiment           |
| No market data     | Error message displayed     |

### Benchmarking

The application uses Streamlit caching for frequently retrieved data such as the USD/INR exchange rate and historical market data.

This reduces unnecessary external API requests during repeated interactions.

---

## Future Improvements

* Add more cryptocurrencies
* Add additional technical indicators such as:

  * RSI
  * MACD
  * Bollinger Bands
* Improve sentiment analysis using a finance-specific NLP model
* Combine multiple forecasting models
* Add historical forecast accuracy metrics
* Add model performance comparison
* Add portfolio tracking
* Add price alerts
* Add more advanced risk analysis
* Improve error handling for API/network failures
* Deploy the application online
* Store historical predictions and compare them against actual prices

---

## What I Learned

Through this project, I learned how to:

* Retrieve financial data using APIs
* Process time-series data using Pandas
* Convert and normalize financial data
* Perform basic NLP-based sentiment analysis
* Calculate technical indicators such as SMA
* Build time-series forecasting models using Prophet
* Create interactive dashboards using Streamlit
* Create interactive visualizations using Plotly
* Combine multiple data-processing techniques into a single application
* Handle missing data and external API failures
* Design a complete data-driven Python application

---

## Disclaimer

CryptoPulse AI is an **educational project** designed to demonstrate data analysis, sentiment analysis, visualization, and time-series forecasting.

Cryptocurrency markets are highly volatile, and the generated **Buy, Hold, and Sell signals should not be treated as financial advice or guaranteed predictions.**




