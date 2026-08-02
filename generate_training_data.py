"""
generate_training_data.py
---------------------------
Generates a synthetic but realistic dataset of household lifestyle
profiles + their computed carbon footprint, used to train the
RandomForest footprint-classification model.
"""

import numpy as np
import pandas as pd
from emission_factors import TRANSPORT_FACTORS, DIET_FACTORS
from carbon_calculator import calculate_footprint, classify_footprint

np.random.seed(42)

N = 4000
transport_modes = list(TRANSPORT_FACTORS.keys())
diet_types = list(DIET_FACTORS.keys())

rows = []
for _ in range(N):
    inputs = {
        "transport_mode": np.random.choice(transport_modes, p=[0.28, 0.12, 0.05, 0.08, 0.17, 0.15, 0.15]),
        "transport_km_per_week": max(0, np.random.normal(80, 70)),
        "electricity_kwh_per_month": max(10, np.random.normal(160, 110)),
        "lpg_kg_per_month": max(0, np.random.normal(8, 6)),
        "diet_type": np.random.choice(diet_types, p=[0.25, 0.45, 0.2, 0.1]),
        "waste_kg_per_week": max(0, np.random.normal(6, 4)),
        "flights_km_per_year": max(0, np.random.choice(
            [0, 800, 2500, 6000, 12000], p=[0.6, 0.18, 0.12, 0.07, 0.03]
        ) * np.random.uniform(0.3, 1.5)),
    }
    result = calculate_footprint(inputs)
    label = classify_footprint(result["Total"])
    row = {**inputs, **{f"co2_{k.lower().replace(' ', '_').replace('(', '').replace(')', '')}": v
                          for k, v in result.items()}}
    row["footprint_class"] = label
    rows.append(row)

df = pd.DataFrame(rows)
df.to_csv("training_data.csv", index=False)
print(f"Generated {len(df)} rows -> training_data.csv")
print(df["footprint_class"].value_counts())
