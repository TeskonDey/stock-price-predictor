import pandas as pd

def add_features(df):
    df['MA10'] = df['Close'].rolling(window=10).mean()
    df['MA50'] = df['Close'].rolling(window=50).mean()
    
    df['Return'] = df['Close'].pct_change()
    
    df.dropna(inplace=True)
    
    return df
