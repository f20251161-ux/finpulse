import yfinance as yf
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
    stock=yf.Ticker(ticker)
    info=stock.info

    print(f"Company: {info.get('longName')}")
    print(f"Current Price: {info.get('currentPrice')}")
    print(f"MarketCap: {info.get('marketCap')}")
    print(f"TrailingPE: {info.get('trailingPE')}")
    print(f"TrailingEps: {info.get('trailingEps')}")
