import sqlite3


def get_connection():
    return sqlite3.connect("finpulse.db")


connection = get_connection()
cursor = connection.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS companies (

    ticker TEXT PRIMARY KEY,

    name TEXT,

    sector TEXT

)

""")
cursor.execute("""

CREATE TABLE IF NOT EXISTS market_data (

    ticker TEXT,

    date TEXT,

    price REAL,

    market_cap INTEGER,

    pe_ratio REAL,

    eps REAL,

    PRIMARY KEY (ticker, date),

    FOREIGN KEY (ticker) REFERENCES companies(ticker)

)

""")
connection.commit()

print("Database connected")


def save_stock_data(ticker, name, sector, date, price, market_cap, pe_ratio, eps):
    print(f"Saving {ticker}")

    cursor.execute("""
INSERT OR REPLACE INTO companies (ticker, name, sector)
VALUES (?, ?, ?)
""", (ticker, name, sector))
    cursor.execute("""
INSERT OR REPLACE INTO market_data
(ticker, date, price, market_cap, pe_ratio, eps)
VALUES (?, ?, ?, ?, ?, ?)
""", (ticker, date, price, market_cap, pe_ratio, eps))

    connection.commit()


def get_all_companies():
    cursor.execute("SELECT * FROM companies")
    return cursor.fetchall()


def get_all_stocks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        companies.ticker,
        companies.name,
        companies.sector,
        market_data.price,
        market_data.market_cap,
        market_data.pe_ratio,
        market_data.eps
    FROM companies
    JOIN market_data
    ON companies.ticker = market_data.ticker
    WHERE market_data.date = (
        SELECT MAX(md.date)
        FROM market_data md
        WHERE md.ticker = companies.ticker
    )
    """)

    rows = cursor.fetchall()

    connection.close()

    stocks = []

    for row in rows:
        stock = {
            "ticker": row[0],
            "name": row[1],
            "sector": row[2],
            "price": row[3],
            "market_cap": row[4],
            "pe_ratio": row[5],
            "eps": row[6]
        }

        stocks.append(stock)

    return stocks


def get_stock(ticker):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT
        companies.ticker,
        companies.name,
        companies.sector,
        market_data.price,
        market_data.market_cap,
        market_data.pe_ratio,
        market_data.eps
    FROM companies
    JOIN market_data
    ON companies.ticker = market_data.ticker
    WHERE companies.ticker = ?
    """, (ticker,))

    row = cursor.fetchone()

    connection.close()

    if row is None:
        return None

    stock = {
        "ticker": row[0],
        "name": row[1],
        "sector": row[2],
        "price": row[3],
        "market_cap": row[4],
        "pe_ratio": row[5],
        "eps": row[6]
    }

    return stock
def get_stock_history(ticker):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT date, price
    FROM market_data
    WHERE ticker = ?
    ORDER BY date ASC
    """, (ticker,))

    rows = cursor.fetchall()

    connection.close()

    return rows


def get_market_summary():
    connection = get_connection()
    cursor = connection.cursor()

    # Get the two most recent trading dates
    cursor.execute("""
    SELECT DISTINCT date
    FROM market_data
    ORDER BY date DESC
    LIMIT 2
    """)

    dates = cursor.fetchall()

    # We need two dates to calculate gains/losses
    if len(dates) < 2:
        connection.close()
        return {
            "message": "Not enough historical data"
        }

    latest_date = dates[0][0]
    previous_date = dates[1][0]

    # Get average P/E for the latest date
    cursor.execute("""
    SELECT AVG(pe_ratio)
    FROM market_data
    WHERE date = ?
    AND pe_ratio IS NOT NULL
    """, (latest_date,))

    average_pe = cursor.fetchone()[0]

    # Get latest and previous prices
    cursor.execute("""
    SELECT ticker, price
    FROM market_data
    WHERE date = ?
    """, (latest_date,))

    latest_prices = dict(cursor.fetchall())

    cursor.execute("""
    SELECT ticker, price
    FROM market_data
    WHERE date = ?
    """, (previous_date,))

    previous_prices = dict(cursor.fetchall())

    connection.close()

    # Calculate percentage changes
    changes = []

    for ticker in latest_prices:
        if ticker in previous_prices and previous_prices[ticker] != 0:

            change = (
                (latest_prices[ticker] - previous_prices[ticker])
                / previous_prices[ticker]
            ) * 100

            changes.append((ticker, change))

    # Find biggest gainer and loser
    top_gainer = max(changes, key=lambda x: x[1])
    top_loser = min(changes, key=lambda x: x[1])

    return {
        "average_pe": average_pe,
        "top_gainer": {
            "ticker": top_gainer[0],
            "change_percent": top_gainer[1]
        },
        "top_loser": {
            "ticker": top_loser[0],
            "change_percent": top_loser[1]
        }
    }
