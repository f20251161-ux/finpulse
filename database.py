import sqlite3
connection = sqlite3.connect("finpulse.db")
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



