import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

# 1. จำลองข้อมูล (วันที่ 1-10 และราคาหุ้นที่ค่อยๆ สูงขึ้นแบบไม่เป็นเส้นตรง)
days = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]).reshape(-1, 1)
prices = np.array([100, 102, 105, 110, 115, 114, 120, 128, 135, 140])

# 2. สร้าง Linear Regression Model
model = LinearRegression()
model.fit(days, prices)

# 3. ทำนายราคาในวันที่ 11
next_day = np.array([[11]])
predicted_price = model.predict(next_day)

print(f"ราคาหุ้นที่คาดการณ์ในวันที่ 11 คือ: {predicted_price[0]:.2f} บาท")

# 4. แสดงผลเป็นกราฟ
plt.scatter(days, prices, color='blue', label='Actual Price')
plt.plot(days, model.predict(days), color='red', label='Trend Line')
plt.xlabel('Days')
plt.ylabel('Price')
plt.legend()
plt.show()