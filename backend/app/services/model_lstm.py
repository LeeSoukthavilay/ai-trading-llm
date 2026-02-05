
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
import os

class LSTMModel:
    def __init__(self, seq_length=60, features=2):
        self.seq_length = seq_length
        self.features = features
        self.model = self._build_model()

    def _build_model(self):
        model = Sequential([
            LSTM(64, return_sequences=True, input_shape=(self.seq_length, self.features)),
            Dropout(0.2),
            LSTM(32, return_sequences=False),
            Dropout(0.2),
            Dense(1)
        ])
        model.compile(optimizer='adam', loss='mean_squared_error')
        return model

    def train(self, X_train, y_train, epochs=15, batch_size=32):
        self.model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, verbose=0)

    def predict(self, X_input):
        return self.model.predict(X_input)

    def predict_next_day(self, last_sequence, scaler):
        # Input shape: (1, 60, 2)
        prediction_scaled = self.model.predict(last_sequence)
        
        # Inverse transform
        # Create dummy array with correct shape for inverse_transform
        dummy = np.zeros(shape=(1, self.features))
        dummy[0, 0] = prediction_scaled[0, 0]
        
        prediction = scaler.inverse_transform(dummy)[0, 0]
        return prediction

lstm_service = LSTMModel()
