import yfinance as yf
import pandas as pd

def get_stock_data(ticker="AAPL", start="2015-01-01", end="2025-01-01"):
    """
    Download stock data from Yahoo Finance.
    
    Parameters:
        ticker (str): Stock ticker symbol (e.g., "AAPL", "GOOG")
        start (str): Start date in YYYY-MM-DD format
        end (str): End date in YYYY-MM-DD format
    
    Returns:
        pandas.DataFrame: Stock data with Date, Open, High, Low, Close, Adj Close, Volume
    """
    data = yf.download(ticker, start=start, end=end)
    data.reset_index(inplace=True)   
    return data
