"""
carbon_calculator.py
---------------------
Computes an individual's estimated annual carbon footprint (kg CO2e/year)
from user-provided lifestyle inputs, broken down by category.
"""

from emission_factors import (
    TRANSPORT_FACTORS,
    ELECTRICITY_FACTOR,
    LPG_FACTOR,
    DIET_FACTORS,
    WASTE_FACTOR,
    FLIGHT_FACTOR,
)


def calculate_footprint(inputs: dict) -> dict:
    """
    inputs = {
        "transport_mode": str,
        "transport_km_per_week": float,
        "electricity_kwh_per_month": float,
        "lpg_kg_per_month": float,
        "diet_type": str,
        "waste_kg_per_week": float,
        "flights_km_per_year": float,
    }
    Returns a dict with per-category annual kg CO2e and the total.
    """
    transport_annual = (
        TRANSPORT_FACTORS.get(inputs["transport_mode"], 0.15)
        * inputs["transport_km_per_week"]
        * 52
    )
    electricity_annual = ELECTRICITY_FACTOR * inputs["electricity_kwh_per_month"] * 12
    lpg_annual = LPG_FACTOR * inputs["lpg_kg_per_month"] * 12
    diet_annual = DIET_FACTORS.get(inputs["diet_type"], 5.0) * 365
    waste_annual = WASTE_FACTOR * inputs["waste_kg_per_week"] * 52
    flight_annual = FLIGHT_FACTOR * inputs.get("flights_km_per_year", 0)

    breakdown = {
        "Transport": round(transport_annual, 1),
        "Electricity": round(electricity_annual, 1),
        "Cooking (LPG)": round(lpg_annual, 1),
        "Diet": round(diet_annual, 1),
        "Waste": round(waste_annual, 1),
        "Air Travel": round(flight_annual, 1),
    }
    total = round(sum(breakdown.values()), 1)
    breakdown["Total"] = total
    return breakdown


def classify_footprint(total_kg_per_year: float) -> str:
    """Simple banding used as a fallback / sanity check alongside the ML model."""
    if total_kg_per_year < 1500:
        return "Low"
    elif total_kg_per_year < 3500:
        return "Moderate"
    elif total_kg_per_year < 6000:
        return "High"
    else:
        return "Very High"
