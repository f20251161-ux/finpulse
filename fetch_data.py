import yfinance as yf
from database import save_stock_data

tickers = [
    "RELIANCE.NS",    # Energy / Conglomerate
    "TCS.NS",         # IT
    "HDFCBANK.NS",    # Private Banking
    "SBIN.NS",        # Public Banking
    "BAJFINANCE.NS",  # NBFC
    "HINDUNILVR.NS",  # FMCG
    "MARUTI.NS",      # Automobile
    "SUNPHARMA.NS",   # Pharmaceuticals
    "LT.NS",          # Engineering / Infrastructure
    "BHARTIARTL.NS",  # Telecom
    "TITAN.NS",       # Consumer Discretionary
    "NTPC.NS",        # Power
    "ONGC.NS",        # Oil & Gas
    "TATASTEEL.NS",   # Metals
    "ULTRACEMCO.NS",  # Cement
    "DRREDDY.NS",     # Pharmaceuticals
    "ASIANPAINT.NS",  # Paints
    "INDIGO.NS",      # Aviation
    "TRENT.NS",       # Retail
    "EICHERMOT.NS"    # Automobile
]
for ticker in tickers:
    stock = yf.Ticker(ticker)
    info = stock.info
    history = stock.history(period="5d")
    for index, row in history.iterrows():
        date_value = index.strftime("%Y-%m-%d")
        price = row["Close"]

        save_stock_data(
            ticker,
            info.get("longName"),
            info.get("sector"),
            date_value,
            price,
            info.get("marketCap"),
            info.get("trailingPE"),
            info.get("trailingEps")
        )
