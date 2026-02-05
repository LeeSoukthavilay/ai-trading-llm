import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# สมมติว่าเรามีไฟล์ stock_data.csv
# df = pd.read_csv('stock_data.csv')

# จำลองข้อมูลที่มักเจอในไฟล์ CSV
data = {
    'Date': ['2026-02-01', '2026-02-02', '2026-02-03', '2026-02-04'],
    'Close_Price': [150.5, 152.0, None, 155.2], # มีค่าว่าง (NaN)
    'Volume': [1000, 1200, 1100, 1300]
}
df = pd.DataFrame(data)

# แปลง Date เป็นรูปแบบ Datetime และสร้าง Column "Day_Count" เพื่อใช้ทำนาย
df['Date'] = pd.to_datetime(df['Date'])
df['Day_Index'] = range(len(df)) 

print("ข้อมูลหลังจัดการวันที่:")
print(df)

# เติมค่าที่ว่าง (None) ด้วยราคาของวันก่อนหน้า
df['Close_Price'] = df['Close_Price'].ffill()

print("\nข้อมูลหลังเติมค่าว่าง:")
print(df)


# เตรียม Features (X) และ Target (y)
X = df[['Day_Index', 'Volume']] # ใช้ทั้งวันที่และปริมาณการซื้อขายทำนาย
y = df['Close_Price']

# แบ่งข้อมูล 80% ไปเรียน, 20% ไปสอบ
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# สร้างและสอนโมเดล
model = LinearRegression()
model.fit(X_train, y_train)

# ลองทำนาย
predictions = model.predict(X_test)
print(f"ราคาที่ทำนายได้: {predictions}")

# คำนวณราคาเฉลี่ยย้อนหลัง 3 วัน (Simple Moving Average)
df['SMA_3'] = df['Close_Price'].rolling(window=3).mean()

print("\nข้อมูลพร้อมค่าเฉลี่ยย้อนหลัง 3 วัน:")
print(df)
