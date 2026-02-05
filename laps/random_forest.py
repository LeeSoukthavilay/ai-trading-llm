import tensorflow as tf
from tensorflow.keras import layers
import sys
import os

# Add parent directory to path to import stock_data
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from stock_data import X_train, X_test, y_train, y_test

# 1. สร้างโครงสร้างสมองกล
model = tf.keras.Sequential([
    layers.Dense(64, activation='relu', input_shape=(X_train.shape[1],)), # รับข้อมูล
    layers.Dense(32, activation='relu'),                                # คิดในใจ
    layers.Dense(1)                                                     # ส่งคำตอบ (ราคา)
])

# 2. กำหนดวิธีการเรียนรู้
model.compile(optimizer='adam', loss='mean_squared_error')

# 3. เริ่มฝึกฝน (Epochs คือจำนวนรอบที่ให้เรียน)
model.fit(X_train, y_train, epochs=50, batch_size=2, verbose=0)

print("Neural Network พร้อมใช้งานแล้ว!")