import streamlit as st
import requests
import subprocess

st.set_page_config(
    page_title="FinPulse",
    page_icon="📈",
    layout="wide"
)

st.title("📈 FinPulse")
st.subheader("Indian Stock Market Dashboard")
if st.button("Refresh Data"):
    with st.spinner("Fetching latest market data..."):
        subprocess.run(
            ["python", "fetch_data.py"],
            check=True
        )

    st.success("Market data updated!")
    st.rerun()

API_URL = "http://127.0.0.1:8000"


def format_market_cap(value):
    if value >= 1_00_00_00_00_000:
        return f"₹{value / 1_00_00_00_00_000:.2f} Lakh Cr"
    elif value >= 1_00_00_00_000:
        return f"₹{value / 1_00_00_00_000:.2f} Cr"
    else:
        return f"₹{value:,.0f}"


# Get stock data from FastAPI
try:
    stocks_response = requests.get(
        f"{API_URL}/stocks",
        timeout=5
    )
    summary_response = requests.get(
        f"{API_URL}/market-summary",
        timeout=5
    )

except requests.exceptions.RequestException:
    st.error(
        "Unable to connect to the FinPulse API. "
        "Please make sure FastAPI is running."
    )
    st.stop()

stocks = stocks_response.json()
summary = summary_response.json()

# Market summary
st.header("Market Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average P/E",
        round(summary["average_pe"], 2)
    )

with col2:
    gainer = summary.get("top_gainer")

    if gainer:
        st.metric(
            "Top Gainer",
            gainer["ticker"],
            f"{gainer['change_percent']:.2f}%"
        )
    else:
        st.metric("Top Gainer", "N/A")

with col3:
    loser = summary.get("top_loser")

    if loser:
        st.metric(
            "Top Loser",
            loser["ticker"],
            f"{loser['change_percent']:.2f}%"
        )
    else:
        st.metric("Top Loser", "N/A")

# Stock table
st.header("Stocks")

st.dataframe(
    stocks,
    use_container_width=True
)
# Historical price chart
st.header("Historical Price")

stock_tickers = [stock["ticker"] for stock in stocks]

selected_ticker = st.selectbox(
    "Select a stock",
    stock_tickers
)

history_response = requests.get(
    f"{API_URL}/stocks/{selected_ticker}/history"
)

history = history_response.json()

if history and isinstance(history, list):
    chart_data = {
        item["date"]: item["price"]
        for item in history
    }

    st.line_chart(chart_data)
else:
    st.warning("No historical data available for this stock.")
# Stock comparison
st.header("Compare Stocks")

selected_stocks = st.multiselect(
    "Select stocks to compare",
    stock_tickers,
    max_selections=3
)

if selected_stocks:
    comparison_data = [
        stock
        for stock in stocks
        if stock["ticker"] in selected_stocks
    ]

    for stock in comparison_data:
        st.subheader(stock["ticker"])

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Price", stock["price"])

        with col2:
            st.metric("P/E", stock["pe_ratio"])

        with col3:
            st.metric("EPS", stock["eps"])

        with col4:
            st.metric("Market Cap", stock["market_cap"])
            # Stock search
st.header("Search Stock")

search_ticker = st.text_input(
    "Enter ticker",
    placeholder="e.g. RELIANCE.NS"
)

if search_ticker:
    search_ticker = search_ticker.upper()

    response = requests.get(
        f"{API_URL}/stocks/{search_ticker}"
    )

    if response.status_code == 200:
        stock = response.json()

        st.subheader(stock["name"])

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Price", stock["price"])

        with col2:
            st.metric("P/E", stock["pe_ratio"])

        with col3:
            st.metric("EPS", stock["eps"])

        with col4:
            st.metric("Market Cap", stock["market_cap"])

    else:
        st.error("Stock not found")
