# 🏠 HouseIQ — Django ML House Price Predictor

A machine learning web application built with Django that predicts house prices using a Gradient Boosting model.

---

## 🚀 Quick Start (3 Steps)

### Step 1 — Install dependencies
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### Step 2 — Train the ML model
```bash
python ml/train_model.py
```
You should see:
```
✅ Model trained successfully!
   R² Score : 0.9xxx
   MAE      : $xx,xxx
   Model saved to: ml/house_model.pkl
```

### Step 3 — Run Django server
```bash
python manage.py migrate
python manage.py runserver
```

Visit: **http://127.0.0.1:8000**

---

## 📁 Project Structure

```
house_prediction/
├── mlproject/              # Django configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── predictor/              # ML web app
│   ├── views.py            # Request handling
│   ├── forms.py            # Input validation
│   ├── ml_model.py         # Load & run ML model
│   ├── models.py           # DB model for history
│   ├── urls.py             # App routing
│   └── templates/
│       └── predictor/
│           ├── base.html
│           ├── index.html  # Input form
│           ├── result.html # Prediction display
│           └── history.html
├── ml/
│   ├── train_model.py      # Training script
│   └── house_model.pkl     # Saved model (after training)
├── .vscode/
│   └── settings.json       # VS Code config
├── manage.py
└── requirements.txt
```

---

## 🤖 ML Model Details

| Property        | Value                        |
|----------------|------------------------------|
| Algorithm      | Gradient Boosting Regressor  |
| Features       | 10 (area, rooms, age, etc.)  |
| Training Data  | 2,000 synthetic samples      |
| R² Score       | ~0.90+                       |
| Pipeline       | StandardScaler + GBR         |

### Features Used
- Area (sq ft)
- Bedrooms & Bathrooms
- Number of Floors
- Garage Spots
- Age of House (years)
- Distance from City (km)
- Condition (1–5 rating)
- Swimming Pool (yes/no)
- Garden (yes/no)

---

## 🔧 VS Code Extensions Recommended
- **Python** (Microsoft)
- **Django** (Baptiste Darthenay)
- **Pylance** (Microsoft)
- **djLint** (template formatting)

---

## 📈 Extending the Project

- Replace synthetic data with a real dataset (e.g., Kaggle House Prices)
- Save predictions to DB using `Prediction` model in `models.py`
- Add charts with `matplotlib` or `Chart.js`
- Add Django REST Framework for an API endpoint
- Deploy to Railway or Heroku
