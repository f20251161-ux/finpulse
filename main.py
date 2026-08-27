from database import get_all_stocks, get_stock, get_market_summary, get_stock_history
from fastapi import FastAPI, HTTPException
app = FastAPI()


@app.get("/stocks")
def stocks():
    data = get_all_stocks()
    return data


@app.get("/market-summary")
def market_summary():
    data = get_market_summary()
    return data


def stock_history(ticker: str):
    data = get_stock_history(ticker)

    if not data:
        return {"message": "Stock not found"}

    return [
        {
            "date": row[0],
            "price": row[1]
        }
        for row in data
    ]


@app.get("/stocks/{ticker}")
def stock(ticker):
    data = get_stock(ticker)

    if data is None:
        raise HTTPException(status_code=404, detail="Stock not found")

    return data


@app.get("/stocks/{ticker}/history")
def stock_history(ticker: str):
    data = get_stock_history(ticker)

    if not data:
        return {"message": "Stock not found"}

    return [
        {
            "date": row[0],
            "price": row[1]
        }
        for row in data
    ]
