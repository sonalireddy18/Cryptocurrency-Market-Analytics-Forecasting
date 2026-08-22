import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go

# ---------------- 1. PAGE SETUP ----------------
st.set_page_config(page_title="Crypto Analytics Dashboard", layout="wide")
st.markdown("""
<style>
    div[data-testid="stMetricValue"] {
        font-size: 1.5rem !important;
        white-space: normal !important;
        overflow: visible !important;
    }
</style>
""", unsafe_allow_html=True)
st.title(" Crypto Market Analytics & Moving Average Dashboard")

# ---------------- 2. USER CONTROLS ----------------
st.sidebar.header("User Settings")
crypto = st.sidebar.selectbox("Select Asset", ["BTC-USD", "ETH-USD", "SOL-USD", "DOGE-USD"])
timeframe = st.sidebar.selectbox("Timeframe", ["6mo", "1y", "2y"], index=1)
short_window = st.sidebar.slider("Short Moving Average (Days)", 5, 30, 20)
long_window = st.sidebar.slider("Long Moving Average (Days)", 30, 100, 50)

# ---------------- 3. DATA FETCHING ----------------
@st.cache_data(ttl=3600)
def load_data(ticker, period):
    df = yf.download(ticker, period=period, auto_adjust=True, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.reset_index(inplace=True)
    return df

@st.cache_data(ttl=3600)
def get_inr_rate():
    try:
        data = yf.Ticker("USDINR=X").history(period="1d")
        return float(data["Close"].iloc[-1])
    except:
        return 83.50

# Ingest and convert
raw_df = load_data(crypto, timeframe)
fx_rate = get_inr_rate()

if raw_df.empty:
    st.error("Error loading data. Please try again.")
    st.stop()

# Convert USD to INR
df = raw_df.copy()
for col in ["Open", "High", "Low", "Close"]:
    df[col] = df[col] * fx_rate

# ---------------- 4. CALCULATIONS ----------------
# Moving averages
df["SMA_Short"] = df["Close"].rolling(window=short_window).mean()
df["SMA_Long"] = df["Close"].rolling(window=long_window).mean()

# Key metrics
current_price = float(df["Close"].iloc[-1])
prev_price = float(df["Close"].iloc[-2])
pct_change = ((current_price - prev_price) / prev_price) * 100
highest_price = float(df["High"].max())
lowest_price = float(df["Low"].min())

# ---------------- 5. DISPLAY DASHBOARD ----------------
c1, c2, c3, c4 = st.columns(4)
c1.metric("Current Price (INR)", f"₹{current_price:,.2f}", f"{pct_change:+.2f}%")
c2.metric(f"{timeframe} High", f"₹{highest_price:,.2f}")
c3.metric(f"{timeframe} Low", f"₹{lowest_price:,.2f}")

# Crossover Signal
last_short = df["SMA_Short"].iloc[-1]
last_long = df["SMA_Long"].iloc[-1]
if last_short > last_long:
    c4.metric("Market Trend", "🟢 Bullish ")
else:
    c4.metric("Market Trend", "🔴 Bearish ")

st.markdown("---")

# Interactive Price Chart
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], name="Closing Price", line=dict(color="#1f77b4", width=2)))
fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA_Short"], name=f"{short_window}-Day SMA", line=dict(color="#2ca02c", dash="dot")))
fig.add_trace(go.Scatter(x=df["Date"], y=df["SMA_Long"], name=f"{long_window}-Day SMA", line=dict(color="#d62728", dash="dash")))

fig.update_layout(
    title=f"{crypto} Price Chart with Trendlines",
    yaxis_title="Price (INR)",
    xaxis_title="Date",
    hovermode="x unified"
)
st.plotly_chart(fig, use_container_width=True)

# Historical Data Table
with st.expander("View Raw Historical Data"):
    st.dataframe(df[["Date", "Open", "High", "Low", "Close", "SMA_Short", "SMA_Long"]].tail(15))