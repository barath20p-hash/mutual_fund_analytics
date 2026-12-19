import os
import pandas as pd
import yfinance as yf


def fetch_fund_data(symbol, period="1y"):
    data = yf.download(symbol, period=period)
    if not data.empty:
        os.makedirs("data/raw", exist_ok=True)
        output_path = os.path.join("data", "raw", f"{symbol}.csv")
        data.to_csv(output_path)
        print(f"{symbol} data saved successfully")
    else:
        print("No data found")


if __name__ == "__main__":
    fetch_fund_data("HDFCBANK.NS")