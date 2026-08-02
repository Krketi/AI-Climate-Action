"""
emission_factors.py
--------------------
Reference emission factors (kg CO2e per unit) used by EcoTrack AI.
Sources are approximated from publicly available averages
(EPA, DEFRA, IPCC) for educational / prototype purposes.
"""

# Transportation (kg CO2e per km)
TRANSPORT_FACTORS = {
    "Car (Petrol)": 0.192,
    "Car (Diesel)": 0.171,
    "Car (Electric)": 0.053,
    "Motorbike": 0.103,
    "Bus": 0.089,
    "Train / Metro": 0.041,
    "Bicycle / Walk": 0.0,
}

# Electricity (kg CO2e per kWh) - grid average
ELECTRICITY_FACTOR = 0.82

# LPG / Cooking gas (kg CO2e per kg of LPG)
LPG_FACTOR = 2.98

# Diet (kg CO2e per day, average footprint by diet type)
DIET_FACTORS = {
    "Heavy Meat Diet": 7.2,
    "Average / Mixed Diet": 5.0,
    "Vegetarian": 3.8,
    "Vegan": 2.9,
}

# Waste (kg CO2e per kg of waste sent to landfill, non-recycled)
WASTE_FACTOR = 0.58

# Air travel (kg CO2e per km, short/long haul average)
FLIGHT_FACTOR = 0.15

# National / global reference benchmarks (kg CO2e per year) for context
BENCHMARKS = {
    "India (avg)": 1900,
    "Global (avg)": 4700,
    "Paris Agreement 1.5°C target": 2000,
    "USA (avg)": 14700,
}
