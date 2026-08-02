"""
recommendation_engine.py
--------------------------
Generates personalized, prioritized recommendations based on which
category contributes most to the user's footprint (informed by the
ML model's feature importances) and their specific input values.
"""

RECOMMENDATION_LIBRARY = {
    "Transport": [
        "Switch 2 car trips a week to bus/metro to cut transport emissions by up to 25%.",
        "Consider carpooling for your commute — sharing rides can halve your per-trip emissions.",
        "If your trips are under 3 km, walking or cycling eliminates that emission entirely.",
        "An electric or hybrid vehicle could cut your transport footprint by roughly 60-70%.",
    ],
    "Electricity": [
        "Switch to LED lighting and energy-efficient appliances — typically saves 10-15% on electricity use.",
        "Unplug idle devices and use smart power strips to reduce phantom load.",
        "Consider a rooftop solar connection; even a small setup can offset 20-40% of household electricity emissions.",
        "Shift heavy appliance use (washing machine, water heater) to off-peak, lower-carbon grid hours.",
    ],
    "Cooking (LPG)": [
        "Use pressure cookers and lids while cooking to cut LPG consumption by up to 30%.",
        "Consider an induction cooktop powered by cleaner grid/solar electricity.",
        "Batch-cook meals to reduce the number of separate heating cycles.",
    ],
    "Diet": [
        "Reducing red meat to 2-3 times a week can cut diet-related emissions by roughly 30%.",
        "Try one plant-based day per week ('Meatless Monday') — small, sustainable habit change.",
        "Buy local and seasonal produce to reduce transport-related food emissions.",
    ],
    "Waste": [
        "Segregate and compost organic waste — composting can cut landfill-related emissions significantly.",
        "Reduce single-use plastics; switch to reusable bags, bottles, and containers.",
        "Recycle paper, glass, and metal — recycled materials require far less energy to reprocess.",
    ],
    "Air Travel": [
        "Combine multiple trips into one longer journey to reduce total flights per year.",
        "Choose direct flights when possible — takeoffs/landings are the most emission-intensive phase.",
        "Offset unavoidable flights through verified carbon offset programs.",
    ],
}


def get_recommendations(breakdown: dict, top_n: int = 3) -> list:
    """
    breakdown: dict of category -> annual kg CO2e (as returned by calculate_footprint,
    excluding the 'Total' key).
    Returns the top_n categories with tailored recommendations, ranked by contribution.
    """
    categories = {k: v for k, v in breakdown.items() if k != "Total"}
    ranked = sorted(categories.items(), key=lambda x: x[1], reverse=True)

    output = []
    for category, value in ranked[:top_n]:
        tips = RECOMMENDATION_LIBRARY.get(category, [])
        output.append({
            "category": category,
            "annual_kg_co2e": value,
            "tips": tips,
        })
    return output


def generate_summary_message(total_kg: float, footprint_class: str) -> str:
    messages = {
        "Low": "Excellent! Your footprint is well below average. Keep up these sustainable habits.",
        "Moderate": "You're doing reasonably well, but there's room to reduce your footprint further.",
        "High": "Your footprint is above the sustainable target. Focus on your top contributing category first.",
        "Very High": "Your footprint is significantly above target — small changes in your top category can have a big impact.",
    }
    return f"Estimated annual footprint: {total_kg:,.0f} kg CO2e. {messages.get(footprint_class, '')}"
