# src/ingest.py

import os
from datetime import datetime, timedelta
import pandas as pd
import yfinance as yf
from fredapi import Fred
from dotenv import load_dotenv

from config import FRED_SERIES, YF_TICKERS, LOOKBACK_YEARS


def fetch_fred_data(start_date: str) -> pd.DataFrame:
    """Pulls US yields and credit spreads from FRED."""
    load_dotenv()  # Reads your .env file
    api_key = os.getenv("FRED_API_KEY")
    if not api_key:
        raise ValueError("FRED_API_KEY not found. Check your .env file.")

    fred = Fred(api_key=api_key)
    frames = {}

    for label, series_id in FRED_SERIES.items():
        print(f"Fetching FRED: {label} ({series_id})...")
        frames[label] = fred.get_series(series_id, observation_start=start_date)

    df = pd.DataFrame(frames)
    df.index = pd.to_datetime(df.index)
    return df


def fetch_yahoo_data(start_date: str) -> pd.DataFrame:
    """Pulls global and Indian market prices from Yahoo Finance."""
    tickers = list(YF_TICKERS.values())
    print(f"Fetching Yahoo Finance: {len(tickers)} tickers...")

    raw = yf.download(tickers, start=start_date, auto_adjust=True, progress=False)
    df = raw["Close"].copy()

    # Rename columns from ticker symbols (e.g. ^NSEI) to clean names (NIFTY50)
    reverse_map = {v: k for k, v in YF_TICKERS.items()}
    df = df.rename(columns=reverse_map)
    df.index = pd.to_datetime(df.index).tz_localize(None)
    return df


def run_quality_checks(df: pd.DataFrame) -> None:
    """Flags stale feeds or extreme single-day price glitches."""
    print("\n--- Running Data Quality Checks ---")
    today = pd.Timestamp.today().normalize()

    # Check 1: Staleness (is the latest data point older than 4 calendar days?)
    last_date = df.index.max()
    days_old = (today - last_date).days
    if days_old > 4:
        print(f"[WARNING] Latest data is {days_old} days old (last date: {last_date.date()})")
    else:
        print(f"[OK] Data is fresh. Latest date: {last_date.date()}")

    # Check 2: Extreme single-day spikes (>20%) in market prices (excluding VIX & yields)
    price_cols = ["NIFTY50", "SP500", "USD_INR", "GOLD", "BRENT_CRUDE"]
    returns = df[price_cols].pct_change()
    spikes = (returns.abs() > 0.20).sum()

    for col, count in spikes.items():
        if count > 0:
            print(f"[WARNING] {col} has {count} day(s) with >20% move. Inspect for data errors.")
    if spikes.sum() == 0:
        print("[OK] No abnormal >20% single-day price spikes detected.")


def main():
    start_date = (datetime.today() - timedelta(days=365 * LOOKBACK_YEARS)).strftime("%Y-%m-%d")

    # 1. Fetch both sources
    fred_df = fetch_fred_data(start_date)
    yf_df = fetch_yahoo_data(start_date)

    # 2. Combine into one master table aligned by business days
    master_df = pd.concat([fred_df, yf_df], axis=1).sort_index()
    master_df = master_df[master_df.index.dayofweek < 5]  # Keep Mon-Fri only

    # Forward-fill holiday gaps, then drop any leading rows that are still empty
    master_df = master_df.ffill().dropna()

    # 3. Run governance checks
    run_quality_checks(master_df)

    # 4. Save clean outputs
    os.makedirs("data", exist_ok=True)
    master_df.to_parquet("data/market_data.parquet")
    master_df.to_csv("data/market_data_preview.csv")  # Easy to open in Excel

    print(f"\nSuccess! Saved {len(master_df)} trading days across {len(master_df.columns)} indicators.")
    print("Preview of the last 3 rows:")
    print(master_df.tail(3).round(2))


if __name__ == "__main__":
    main()