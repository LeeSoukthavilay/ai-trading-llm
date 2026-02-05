from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from stock_data import df

# 1. สร้าง Label: ถ้าราคาพรุ่งนี้ > ราคาจดลวันนี้ ให้เป็น 1 (Up) นอกนั้นเป็น 0 (Down)
df['Target'] = (df['Close_Price'].shift(-1) > df['Close_Price']).astype(int)

# ลบแถวสุดท้ายออกเพราะไม่มีข้อมูล "พรุ่งนี้" ให้เปรียบเทียบ
df_class = df.dropna()

# 2. แบ่งข้อมูล
X_c = df_class[['Day_Index', 'Volume']]
y_c = df_class['Target']
X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(X_c, y_c, test_size=0.2)

# 3. สร้าง Classifier Model
clf = RandomForestClassifier(n_estimators=100)
clf.fit(X_train_c, y_train_c)

# 4. วัดความแม่นยำ (Accuracy)
c_preds = clf.predict(X_test_c)
print(f"ความแม่นยำในการทายทิศทาง: {accuracy_score(y_test_c, c_preds) * 100:.2f}%")