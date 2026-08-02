"""
train_model.py
----------------
Trains a RandomForestClassifier to predict a user's carbon-footprint
band (Low / Moderate / High / Very High) from their lifestyle inputs.
This is the supervised-learning core of EcoTrack AI: instead of only
using a fixed rule-based formula, the app uses a trained model so it
can also report a confidence score and feature importances (i.e.
which lifestyle factor is driving the user's footprint the most).
"""

import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

df = pd.read_csv("training_data.csv")

FEATURES = [
    "transport_mode", "transport_km_per_week", "electricity_kwh_per_month",
    "lpg_kg_per_month", "diet_type", "waste_kg_per_week", "flights_km_per_year",
]
TARGET = "footprint_class"

encoders = {}
X = df[FEATURES].copy()
for col in ["transport_mode", "diet_type"]:
    le = LabelEncoder()
    X[col] = le.fit_transform(X[col])
    encoders[col] = le

y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42)
model.fit(X_train, y_train)

preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Test Accuracy: {acc:.3f}")
print(classification_report(y_test, preds))

joblib.dump({"model": model, "encoders": encoders, "features": FEATURES}, "footprint_model.pkl")
print("Saved model -> footprint_model.pkl")

importances = pd.Series(model.feature_importances_, index=FEATURES).sort_values(ascending=False)
print("\nFeature importances:\n", importances)
