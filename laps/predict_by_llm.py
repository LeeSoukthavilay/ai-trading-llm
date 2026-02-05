
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
import matplotlib.pyplot as plt
import streamlit as st
from textblob import TextBlob

# ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="Advanced Gold Price Prediction", layout="wide")

st.title("Advanced Gold Price Prediction Dashboard (Multi-Feature & Sentiment)")

# --------------------------------------------------------------------------------
# 1. ส่วนรับ Input และ Sentiment Analysis
# --------------------------------------------------------------------------------
col1, col2 = st.columns([2, 1])

with col1:
    ticker = st.text_input("ใส่ชื่อสัญลักษณ์ทองคำ (เช่น GC=F, GLD)", "GC=F")

with col2:
    st.subheader("Sentiment Analysis (News)")
    # ตัวอย่างจำลอง (ในระบบจริงควรดึงจาก News API)
    default_news = "Gold prices surge as inflation fears rise and dollar weakens."
    news_text = st.text_area("ใส่พาดหัวข่าวเพื่อวิเคราะห์:", default_news)
    
    if news_text:
        blob = TextBlob(news_text)
        sentiment = blob.sentiment.polarity
        
        if sentiment > 0.1:
            st.markdown(f"**ทิศทางข่าว:** 📈 <span style='color:green'>เชิงบวก (Positive)</span> ({sentiment:.2f})", unsafe_allow_html=True)
        elif sentiment < -0.1:
            st.markdown(f"**ทิศทางข่าว:** 📉 <span style='color:red'>เชิงลบ (Negative)</span> ({sentiment:.2f})", unsafe_allow_html=True)
        else:
            st.markdown(f"**ทิศทางข่าว:** 😐 <span style='color:grey'>เป็นกลาง (Neutral)</span> ({sentiment:.2f})", unsafe_allow_html=True)

# --------------------------------------------------------------------------------
# 2. Data Loading (Gold + USD Index)
# --------------------------------------------------------------------------------
@st.cache_data
def load_data(symbol):
    # ดึงราคาทองคำ
    gold = yf.download(symbol, start='2020-01-01', end='2026-02-01')
    
    # ดึงค่าเงินดอลลาร์ (USD Index)
    usd = yf.download('DX-Y.NYB', start='2020-01-01', end='2026-02-01')
    
    if gold.empty or usd.empty:
        return pd.DataFrame()
        
    # เลือกแค่ราคา Close
    gold = gold[['Close']]
    usd = usd[['Close']]
    
    # รวมข้อมูล (Merge)
    data = pd.concat([gold, usd], axis=1)
    data.columns = ['Gold_Close', 'USD_Index']
    
    # จัดการ Missing Values
    data = data.ffill().dropna()
    return data

if ticker:
    data = load_data(ticker)
    
    if data.empty:
        st.error(f"ไม่พบข้อมูลสำหรับ {ticker} หรือ DX-Y.NYB")
    else:
        # แสดงกราฟราคาคู่กัน
        st.subheader("Market Data: Gold vs USD Index")
        st.line_chart(data)

        # --------------------------------------------------------------------------------
        # 3. Preprocessing (Multi-Feature)
        # --------------------------------------------------------------------------------
        # Scale ข้อมูลทั้งสองคอลัมน์
        scaler = MinMaxScaler(feature_range=(0, 1))
        scaled_data = scaler.fit_transform(data)

        def create_sequences(dataset, seq_length):
            X, y = [], []
            for i in range(seq_length, len(dataset)):
                X.append(dataset[i-seq_length:i]) # เก็บทั้ง 2 features (Gold, USD)
                y.append(dataset[i, 0])          # ทายแค่ Gold (Column 0)
            return np.array(X), np.array(y)

        SEQ_LENGTH = 60
        X, y = create_sequences(scaled_data, SEQ_LENGTH)
        
        # --------------------------------------------------------------------------------
        # 4. Model Training (Multi-Feature LSTM)
        # --------------------------------------------------------------------------------
        @st.cache_resource
        def train_model(X_train, y_train):
            model = Sequential([
                # Input Shape = (60, 2) เพราะมี Gold และ USD
                LSTM(64, return_sequences=True, input_shape=(X_train.shape[1], X_train.shape[2])),
                Dropout(0.2),
                LSTM(32, return_sequences=False),
                Dropout(0.2),
                Dense(1)
            ])
            model.compile(optimizer='adam', loss='mean_squared_error')
            model.fit(X_train, y_train, epochs=15, batch_size=32, verbose=0)
            return model

        # ปุ่มเริ่มทำนาย
        if st.button('🚀 Start AI Prediction (Backtest & Forecast)'):
            with st.spinner('AI กำลังเรียนรู้ความสัมพันธ์ของ Gold & Dollar...'):
                # แบ่งข้อมูลสำหรับ Backtest (ใช้ 1 ปีล่าสุดเป็น Test Set ถ้าข้อมูลพอ)
                test_size = 252 # ประมาณ 1 ปีเทรด
                if len(X) > test_size + SEQ_LENGTH:
                    X_train = X[:-test_size]
                    y_train = y[:-test_size]
                    X_test = X[-test_size:]
                    y_test = y[-test_size:]
                else:
                    # ถ้าข้อมูลน้อย ให้ใช้ทั้งหมดเทรน (Demo)
                    X_train, y_train = X, y
                    X_test, y_test = X[-50:], y[-50:] # Test แค่ 50 วันท้าย

                # Train Model
                model = train_model(X_train, y_train)

                # --------------------------------------------------------------------------------
                # 5. Make Predictions (For Backtest View)
                # --------------------------------------------------------------------------------
                predictions_scaled = model.predict(X_test)
                
                # Inverse Transform เฉพาะค่า Gold
                # เราต้องสร้าง array ให้ shape ตรงกับ scaler (n, 2) เพื่อ inverse
                # โดยเราจะใช้ dummy value สำหรับช่อง USD Index เพราะเราไม่สนค่า Inverse ของ USD ตรงนี้
                dummy_usd = np.zeros(shape=(len(predictions_scaled), 1))
                pred_input = np.concatenate([predictions_scaled, dummy_usd], axis=1)
                
                predictions_actual = scaler.inverse_transform(pred_input)[:, 0]
                
                # ดึงค่าจริง (y_test) กลับมาเป็นสเกลปกติด้วยวิธีเดียวกัน
                y_test_reshaped = y_test.reshape(-1, 1)
                y_test_input = np.concatenate([y_test_reshaped, dummy_usd], axis=1)
                y_test_actual = scaler.inverse_transform(y_test_input)[:, 0]

                # --------------------------------------------------------------------------------
                # 6. Forecast Next Day
                # --------------------------------------------------------------------------------
                last_sequence = scaled_data[-SEQ_LENGTH:]
                last_sequence = np.reshape(last_sequence, (1, SEQ_LENGTH, 2))
                next_day_scaled = model.predict(last_sequence)
                
                # Inverse Forecast
                dummy_forecast = np.zeros(shape=(1, 1))
                forecast_input = np.concatenate([next_day_scaled, dummy_forecast], axis=1)
                next_day_price = scaler.inverse_transform(forecast_input)[0, 0]

                # แสดงผลลัพธ์
                st.success(f"🔮 ราคา {ticker} ที่คาดการณ์สำหรับวันถัดไป: **${next_day_price:.2f}**")

                # --------------------------------------------------------------------------------
                # 7. Backtesting Visualization
                # --------------------------------------------------------------------------------
                st.subheader("📊 Backtesting Results (1 Year)")
                
                fig, ax = plt.subplots(figsize=(12, 6))
                
                # สร้างช่วงเวลาสำหรับแกน X (เอาวันที่ท้ายสุดมาใช้)
                dates = data.index[-len(y_test_actual):]
                
                ax.plot(dates, y_test_actual, label='Actual Price', color='blue', alpha=0.6)
                ax.plot(dates, predictions_actual, label='AI Predicted', color='red', linestyle='--')
                
                # เพิ่มจุดสัญญาณซื้อ/ขาย (อย่างง่าย)
                # ถ้า AI ทายว่าพรุ่งนี้ขึ้น (Pred > วันนี้) -> จุดเขียว
                # ถ้า AI ทายว่าพรุ่งนี้ลง (Pred < วันนี้) -> จุดแดง
                # หมายเหตุ: ในกราฟนี้ เทียบ Pred[t] กับ Actual[t-1]
                
                buy_signals = []
                sell_signals = []
                
                for i in range(1, len(predictions_actual)):
                    # ถ้า AI ทำนายราคาของวันนี้ (i) สูงกว่าราคาจริงของเมื่อวาน (i-1) -> Buy Signal เมื่อวาน
                    if predictions_actual[i] > y_test_actual[i-1]:
                        buy_signals.append((dates[i], predictions_actual[i]))
                    else:
                        sell_signals.append((dates[i], predictions_actual[i]))

                if buy_signals:
                    bx, by = zip(*buy_signals)
                    ax.scatter(bx, by, color='green', marker='^', s=30, alpha=0.5, label='Bull Signal')
                
                if sell_signals:
                    sx, sy = zip(*sell_signals)
                    ax.scatter(sx, sy, color='red', marker='v', s=30, alpha=0.5, label='Bear Signal')

                ax.set_title(f"Backtesting: Actual vs AI Predicted ({ticker})")
                ax.set_xlabel("Date")
                ax.set_ylabel("Price (USD)")
                ax.legend()
                ax.grid(True, alpha=0.3)
                
                st.pyplot(fig)