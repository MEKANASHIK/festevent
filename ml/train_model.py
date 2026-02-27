"""
train_model.py - Train and save the House Price Prediction model
Run this FIRST before starting Django server:
    python ml/train_model.py
"""

import numpy as np
import pandas as pd
import joblib
import os
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, r2_score

np.random.seed(42)
n = 2000

# Generate realistic synthetic house data
area          = np.random.randint(500, 5000, n)         # sq ft
bedrooms      = np.random.randint(1, 7, n)
bathrooms     = np.random.randint(1, 5, n)
floors        = np.random.randint(1, 4, n)
garage        = np.random.randint(0, 4, n)              # garage spots
age           = np.random.randint(0, 60, n)             # years old
distance_city = np.random.uniform(1, 50, n)             # km from city
condition     = np.random.randint(1, 6, n)              # 1-5 rating
pool          = np.random.randint(0, 2, n)              # 0 or 1
garden        = np.random.randint(0, 2, n)

# Price formula with realistic weights + noise
price = (
      area          * 120
    + bedrooms      * 8000
    + bathrooms     * 12000
    + floors        * 5000
    + garage        * 15000
    - age           * 2000
    - distance_city * 3000
    + condition     * 20000
    + pool          * 25000
    + garden        * 10000
    + np.random.normal(0, 15000, n)
)
price = np.clip(price, 50000, 2000000)

df = pd.DataFrame({
    'area': area,
    'bedrooms': bedrooms,
    'bathrooms': bathrooms,
    'floors': floors,
    'garage': garage,
    'age': age,
    'distance_city': distance_city,
    'condition': condition,
    'pool': pool,
    'garden': garden,
    'price': price
})

FEATURES = ['area', 'bedrooms', 'bathrooms', 'floors', 'garage',
            'age', 'distance_city', 'condition', 'pool', 'garden']
X = df[FEATURES]
y = df['price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('model', GradientBoostingRegressor(
        n_estimators=200,
        learning_rate=0.1,
        max_depth=5,
        random_state=42
    ))
])

pipeline.fit(X_train, y_train)

y_pred = pipeline.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2  = r2_score(y_test, y_pred)

print(f"✅ Model trained successfully!")
print(f"   R² Score : {r2:.4f}")
print(f"   MAE      : ${mae:,.0f}")

# Save model
os.makedirs('ml', exist_ok=True)
joblib.dump(pipeline, 'ml/house_model.pkl')
print(f"   Model saved to: ml/house_model.pkl")
