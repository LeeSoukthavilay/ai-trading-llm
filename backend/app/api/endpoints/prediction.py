
from fastapi import APIRouter
from app.services.data_loader import data_loader
from app.services.model_lstm import lstm_service
import numpy as np

router = APIRouter()

@router.post("/train-predict")
def train_and_predict():
    # 1. Fetch Data
    data = data_loader.fetch_data()
    if data.empty:
        return {"error": "No data available"}

    # 2. Preprocess
    X, y, scaled_data, scaler = data_loader.preprocess_data(data)
    
    # 3. Train Model
    # Reshape X for LSTM (samples, time_steps, features)
    X = np.reshape(X, (X.shape[0], X.shape[1], 2))
    
    # Splitting for backtesting demo (last 252 days)
    test_size = 252
    if len(X) > test_size + 60:
        X_train = X[:-test_size]
        y_train = y[:-test_size]
    else:
        X_train, y_train = X, y

    lstm_service.train(X_train, y_train, epochs=5) # Fast training for demo

    # 4. Predict Next Day
    last_sequence = scaled_data[-60:]
    last_sequence = np.reshape(last_sequence, (1, 60, 2))
    
    prediction = lstm_service.predict_next_day(last_sequence, scaler)
    
    return {
        "symbol": data_loader.symbol,
        "predicted_price": float(prediction),
        "currency": "USD"
    }
