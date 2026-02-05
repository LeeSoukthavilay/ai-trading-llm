
import yfinance as yf
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import numpy as np

class DataLoader:
    def __init__(self, symbol="GC=F", usd_symbol="DX-Y.NYB"):
        self.symbol = symbol
        self.usd_symbol = usd_symbol
        self.scaler = MinMaxScaler(feature_range=(0, 1))

    def fetch_data(self, start_date="2020-01-01", end_date="2026-02-01"):
        gold = yf.download(self.symbol, start=start_date, end=end_date)
        usd = yf.download(self.usd_symbol, start=start_date, end=end_date)
        
        if gold.empty or usd.empty:
            return pd.DataFrame()

        gold = gold[['Close']]
        usd = usd[['Close']]
        
        data = pd.concat([gold, usd], axis=1)
        data.columns = ['Gold_Close', 'USD_Index']
        data = data.ffill().dropna()
        return data

    def preprocess_data(self, data, seq_length=60):
        scaled_data = self.scaler.fit_transform(data)
        
        X, y = [], []
        for i in range(seq_length, len(scaled_data)):
            X.append(scaled_data[i-seq_length:i])
            y.append(scaled_data[i, 0])
            
        return np.array(X), np.array(y), scaled_data, self.scaler

data_loader = DataLoader()
