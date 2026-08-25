# 📊 Crypto Market Analytics & Moving Average Dashboard

## Overview

**Crypto Market Analytics & Moving Average Dashboard** is an interactive Streamlit application for analyzing cryptocurrency price movements using historical market data.

The dashboard fetches cryptocurrency data using **Yahoo Finance (`yfinance`)**, converts USD-denominated prices into **Indian Rupees (INR)** using the latest USD/INR exchange rate, calculates short- and long-term **Simple Moving Averages (SMA)**, and provides an interactive Plotly visualization.

Users can select different cryptocurrencies, timeframes, and moving-average windows to explore market trends and historical price behavior.

---

![Crypto Dashboard Preview](screenshots/dashboard.png)
![Statistics Preview](screenshots/analysis.png)

---
## Features

* 📈 Interactive cryptocurrency price charts
* 🪙 Supports multiple cryptocurrencies:

  * Bitcoin (BTC)
  * Ethereum (ETH)
  * Solana (SOL)
  * Dogecoin (DOGE)
    
*  Automatic USD-to-INR price conversion
*  Short-term and long-term Simple Moving Averages
* 🟢/🔴 Bullish or bearish trend indication based on SMA relationship
*  Current cryptocurrency price in INR
*  Period high and low price metrics
*  Daily percentage price change
*  Interactive Plotly charts with hover information
*  Expandable historical data table
* ⚡ Cached data fetching for improved performance
*  Sidebar controls for asset, timeframe, and SMA configuration

---

## Tech Stack

| Technology    | Purpose                                 |
| ------------- | --------------------------------------- |
| **Python**    | Core programming language               |
| **Streamlit** | Interactive dashboard and UI            |
| **yfinance**  | Cryptocurrency and currency-market data |
| **Pandas**    | Data processing and calculations        |
| **Plotly**    | Interactive financial visualizations    |

---

## Architecture / How It Works

The application follows a simple data-processing and visualization pipeline:

```text
User Input
    │
    ├── Cryptocurrency
    ├── Timeframe
    ├── Short SMA Window
    └── Long SMA Window
          │
          ▼
    Yahoo Finance
          │
          ├── Cryptocurrency Historical Data
          └── USD/INR Exchange Rate
          │
          ▼
    Data Processing
          │
          ├── USD → INR Conversion
          ├── Short SMA Calculation
          ├── Long SMA Calculation
          ├── Current Price
          ├── Period High/Low
          └── Daily % Change
          │
          ▼
    Trend Analysis
          │
          ├── Short SMA > Long SMA → Bullish
          └── Short SMA ≤ Long SMA → Bearish
          │
          ▼
    Streamlit Dashboard
          │
          ├── Key Metrics
          ├── Interactive Chart
          └── Historical Data Table
```

### Moving Average Calculation

The dashboard calculates Simple Moving Averages using Pandas rolling windows:

```text
SMA = Average of closing prices over N days
```

For example, with a 20-day SMA:

```text
SMA_20 = Mean of the previous 20 closing prices
```

The relationship between the two moving averages is then used as a simple trend indicator:

```text
Short SMA > Long SMA  → Bullish
Short SMA ≤ Long SMA  → Bearish
```

---

## Project Structure

```text
crypto-market-dashboard/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

The main application logic is contained in `app.py`.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/crypto-market-dashboard.git
cd crypto-market-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` file should contain:

```text
streamlit
yfinance
pandas
plotly
```

### 4. Run the application

```bash
streamlit run app.py
```

The dashboard will open in the browser.

---

## Usage

1. Launch the Streamlit application.
2. Select a cryptocurrency from the sidebar.
3. Select the desired historical timeframe.
4. Adjust the short moving-average window.
5. Adjust the long moving-average window.
6. Analyze the displayed:

   * Current price
   * Daily percentage change
   * Period high
   * Period low
   * Market trend
7. Use the interactive chart to examine price and moving-average behavior.
8. Expand the historical data section to inspect recent market data.

---

## Example

For example, a user can configure the dashboard as follows:

```text
Asset:              BTC-USD
Timeframe:          1y
Short SMA:          20 days
Long SMA:           50 days
Currency:           INR
```

The dashboard then displays:

```text
┌─────────────────────────────────────────────────────────┐
│ Current Price │ 1y High │ 1y Low │ Market Trend         │
├─────────────────────────────────────────────────────────┤
│ ₹...          │ ₹...    │ ₹...   │ 🟢 Bullish           │
└─────────────────────────────────────────────────────────┘
```

The interactive chart shows:

* Cryptocurrency closing price
* 20-day SMA
* 50-day SMA

This allows the user to visually compare short-term and long-term price trends.

---

## Design Decisions

### 1. Streamlit for the UI

Streamlit was selected because it allows a Python-based data analysis application to be converted into an interactive web dashboard without requiring a separate frontend framework.

### 2. yfinance for market data

`yfinance` provides a straightforward interface for retrieving historical cryptocurrency and currency-market data from Yahoo Finance.

### 3. Pandas for calculations

Pandas provides efficient data manipulation and built-in rolling-window functionality, making it suitable for calculating moving averages.

### 4. Plotly for visualization

Plotly was chosen instead of static plotting because users can interact with the chart through zooming, panning, and hover information.

### 5. INR conversion

Since cryptocurrency prices returned by the selected Yahoo Finance tickers are denominated in USD, the dashboard converts prices to INR using the USD/INR exchange rate.

### 6. Caching

Streamlit's `st.cache_data` is used for market-data and exchange-rate functions. This reduces unnecessary API requests when users interact with dashboard controls.

---

## Challenges & Solutions

### Challenge 1: Handling Yahoo Finance DataFrames

Depending on the returned data structure, `yfinance` can return columns as a Pandas MultiIndex.

**Solution:**

The application checks for MultiIndex columns and flattens them before processing:

```python
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)
```

### Challenge 2: Currency Conversion

Cryptocurrency prices are retrieved in USD while the dashboard is designed to display prices in INR.

**Solution:**

The application retrieves the USD/INR exchange rate separately and multiplies the relevant price columns by the exchange rate.

### Challenge 3: Reducing Repeated API Calls

Repeatedly downloading market data whenever a Streamlit widget changes can unnecessarily increase network requests.

**Solution:**

The `@st.cache_data(ttl=3600)` decorator caches retrieved data for one hour.

### Challenge 4: Different SMA Window Sizes

Users can choose different short- and long-term windows.

**Solution:**

Pandas' `rolling()` functionality dynamically calculates the moving averages based on the selected window sizes.

### Challenge 5: Missing Market Data

External APIs can occasionally fail or return empty datasets.

**Solution:**

The application checks whether the returned DataFrame is empty and stops the dashboard with an error message when data cannot be loaded.

---

## Testing & Benchmarking

The dashboard was tested across different combinations of:

* Cryptocurrency selections
* Timeframes
* Short SMA windows
* Long SMA windows

### Functional Testing

The following functionality was verified:

```text
✓ Cryptocurrency selection
✓ Timeframe selection
✓ SMA window controls
✓ Historical data retrieval
✓ USD → INR conversion
✓ SMA calculations
✓ High/low calculations
✓ Daily percentage change
✓ Bullish/bearish trend calculation
✓ Interactive Plotly chart
✓ Historical data table
```

### Performance Considerations

Market data and exchange-rate requests are cached for one hour:

```python
@st.cache_data(ttl=3600)
```

This prevents the application from repeatedly downloading the same data during normal user interaction.

The dashboard is primarily designed for **interactive market analysis rather than high-frequency trading**, since the underlying data retrieval and caching strategy is not intended for real-time tick-level processing.

---

## Future Improvements

Potential improvements include:

* 🤖 Add cryptocurrency price forecasting using Prophet or machine-learning models
* 📰 Integrate cryptocurrency news and sentiment analysis
* 📊 Add additional technical indicators such as:

  * EMA
  * RSI
  * MACD
  * Bollinger Bands
*  Add configurable price alerts
*  Add support for multiple display currencies
*  Add volume analysis
*  Add more granular time intervals
*  Allow users to download processed historical data as CSV
*  Add portfolio tracking
*  Add machine-learning-based trend classification
*  Deploy the application using Streamlit Community Cloud
*  Add automated unit tests for data processing and calculations

---

## What I Learned

Through this project, I learned how to build an end-to-end data analytics application using Python.

Key takeaways include:

* Working with external financial APIs using `yfinance`
* Processing time-series data using Pandas
* Calculating moving averages using rolling windows
* Handling different DataFrame structures
* Performing currency conversion on financial datasets
* Building interactive dashboards using Streamlit
* Creating interactive financial charts using Plotly
* Using caching to reduce repeated API requests
* Designing user-configurable analytical dashboards
* Handling missing or unavailable external data
* Structuring a Python project for deployment and GitHub documentation

Overall, this project helped bridge the gap between **Python data analysis, financial data processing, visualization, and interactive web application development**.
