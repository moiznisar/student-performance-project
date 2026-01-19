from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import joblib
import numpy as np
import pandas as pd

df = pd.read_csv("C:\\Users\\dell\\Desktop\\Basic ML projects\\Student Performance\\notebook\\student_clean.csv")

features = ['Hours Studied', 'Sleep Hours', 'Extracurricular Activities',
            'Sample Question Papers Practiced', 'Focus Level', 'Stress Level']

X = df[features]
y = df['Performance Index']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)

joblib.dump(model, 'train_model.pk1')

print("model saved")