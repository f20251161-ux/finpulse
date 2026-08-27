# FinPulse

FinPulse is a stock market monitoring platform built to track Indian listed companies using market data, fundamental metrics, historical prices and an interactive dashboard.

## Features

- Tracks 20 Indian listed companies
- Fetches market data using yFinance
- Stores data in SQLite
- REST API built using FastAPI
- Historical price data
- Average market P/E
- Top gainer and top loser
- Historical price charts
- Company comparison
- Individual stock search
- Refresh market data functionality
- Error handling for unavailable API/data

## Architecture

Yahoo Finance
↓
fetch_data.py
↓
SQLite Database
↓
database.py
↓
FastAPI
↓
dashboard.py
↓
Streamlit Dashboard

## Technology Stack

- Python
- yFinance
- SQLite
- FastAPI
- Uvicorn
- Streamlit
- Requests
- Pandas

## API Endpoints

### GET /stocks

Returns the latest data for all tracked companies.

### GET /stocks/{ticker}

Returns information for a specific company.

### GET /stocks/{ticker}/history

Returns historical prices for a specific company.

### GET /market-summary

Returns market-level information including average P/E, top gainer and top loser.

## Database

FinPulse uses SQLite to store collected market data.

The database contains company information and historical market data, allowing the application to retrieve both current and historical information.

## Running Locally

Activate the virtual environment:

```bash
source venv/bin/activate