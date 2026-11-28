# src/config.py

# How many years of history to pull
LOOKBACK_YEARS = 5

# 1. Interest Rates & Credit Spreads from FRED (measured in % / levels)
FRED_SERIES = {
    "US_2Y": "DGS2",               # US 2-Year Treasury Yield
    "US_5Y": "DGS5",               # US 5-Year Treasury Yield
    "US_10Y": "DGS10",             # US 10-Year Treasury Yield
    "US_30Y": "DGS30",             # US 30-Year Treasury Yield
    "US_HY_OAS": "BAMLH0A0HYM2",   # US High-Yield Credit Spread
    "US_IG_OAS": "BAMLC0A0CM",     # US Investment-Grade Credit Spread
}

# 2. Market Prices & Volatility from Yahoo Finance
YF_TICKERS = {
    "NIFTY50": "^NSEI",
    "INDIA_VIX": "^INDIAVIX",
    "SP500": "^GSPC",
    "US_VIX": "^VIX",
    "USD_INR": "INR=X",
    "GOLD": "GC=F",
    "BRENT_CRUDE": "BZ=F",
}