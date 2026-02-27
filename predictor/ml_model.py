"""
ml_model.py - Load trained model and expose prediction function
"""
import numpy as np
import joblib
import os
from django.conf import settings


_model = None

def get_model():
    global _model
    if _model is None:
        model_path = settings.ML_MODEL_PATH
        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Model not found at {model_path}. "
                "Run: python ml/train_model.py"
            )
        _model = joblib.load(model_path)
    return _model


FEATURES = ['area', 'bedrooms', 'bathrooms', 'floors', 'garage',
            'age', 'distance_city', 'condition', 'pool', 'garden']

FEATURE_LABELS = {
    'area':          'Area (sq ft)',
    'bedrooms':      'Bedrooms',
    'bathrooms':     'Bathrooms',
    'floors':        'Floors',
    'garage':        'Garage Spots',
    'age':           'Age (years)',
    'distance_city': 'Distance from City (km)',
    'condition':     'Condition (1-5)',
    'pool':          'Swimming Pool',
    'garden':        'Garden',
}


def predict_price(form_data: dict) -> dict:
    """
    Accepts a dict of feature values (as strings/numbers),
    returns predicted price and confidence range.
    """
    model = get_model()

    features = np.array([[
        float(form_data['area']),
        int(form_data['bedrooms']),
        int(form_data['bathrooms']),
        int(form_data['floors']),
        int(form_data['garage']),
        int(form_data['age']),
        float(form_data['distance_city']),
        int(form_data['condition']),
        int(form_data['pool']),
        int(form_data['garden']),
    ]])

    price = float(model.predict(features)[0])
    price = max(50000, price)

    # Confidence range ±10%
    low  = price * 0.90
    high = price * 1.10

    return {
        'price':     round(price, -2),   # round to nearest 100
        'price_low':  round(low, -2),
        'price_high': round(high, -2),
    }
