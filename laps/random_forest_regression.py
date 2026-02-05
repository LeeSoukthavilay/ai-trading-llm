from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
from stock_data import X_train, X_test, y_train, y_test

# สร้าง Model (ใช้ต้นไม้ 100 ต้นช่วยกันคิด)
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)

# สอน Model ด้วยข้อมูลชุดเดิม
rf_model.fit(X_train, y_train)

# ทำนายและวัดผล (ใช้ MSE วัดความคลาดเคลื่อน ยิ่งน้อยยิ่งดี)
rf_preds = rf_model.predict(X_test)
mse = mean_squared_error(y_test, rf_preds)

print(f"Random Forest Prediction: {rf_preds}")
print(f"ความคลาดเคลื่อน (MSE): {mse:.4f}")