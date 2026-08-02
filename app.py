"""
app.py
-------
EcoTrack AI — Personal Carbon Footprint Tracker & Reduction Advisor
SDG 13: Climate Action

Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import os

from carbon_calculator import calculate_footprint, classify_footprint
from recommendation_engine import get_recommendations, generate_summary_message
from chatbot import ClimateChatbot
from emission_factors import TRANSPORT_FACTORS, DIET_FACTORS, BENCHMARKS

# ---------------------------------------------------------------
# Page setup
# ---------------------------------------------------------------
st.set_page_config(page_title="EcoTrack AI", page_icon="🌍", layout="wide")

@st.cache_resource
def load_model():
    if os.path.exists("footprint_model.pkl"):
        return joblib.load("footprint_model.pkl")
    return None

@st.cache_resource
def load_chatbot():
    return ClimateChatbot()

model_bundle = load_model()
chatbot = load_chatbot()

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------------------------------------------------------
# Sidebar navigation
# ---------------------------------------------------------------
st.sidebar.title("🌍 EcoTrack AI")
st.sidebar.caption("SDG 13 · Climate Action")
page = st.sidebar.radio("Navigate", ["📊 Dashboard", "🤖 AI Advisor Chat", "📈 History & Goals", "ℹ️ About"])

# ---------------------------------------------------------------
# Shared: sidebar input form
# ---------------------------------------------------------------
st.sidebar.markdown("---")
st.sidebar.subheader("Your Lifestyle Data")

transport_mode = st.sidebar.selectbox("Primary transport mode", list(TRANSPORT_FACTORS.keys()))
transport_km = st.sidebar.slider("Travel distance per week (km)", 0, 500, 100)
electricity_kwh = st.sidebar.slider("Electricity use per month (kWh)", 0, 800, 200)
lpg_kg = st.sidebar.slider("Cooking gas (LPG) per month (kg)", 0, 40, 10)
diet_type = st.sidebar.selectbox("Diet type", list(DIET_FACTORS.keys()))
waste_kg = st.sidebar.slider("Waste generated per week (kg)", 0, 30, 7)
flights_km = st.sidebar.slider("Air travel per year (km)", 0, 20000, 0, step=500)

user_inputs = {
    "transport_mode": transport_mode,
    "transport_km_per_week": transport_km,
    "electricity_kwh_per_month": electricity_kwh,
    "lpg_kg_per_month": lpg_kg,
    "diet_type": diet_type,
    "waste_kg_per_week": waste_kg,
    "flights_km_per_year": flights_km,
}

calculate_clicked = st.sidebar.button("🔍 Calculate My Footprint", use_container_width=True)

if calculate_clicked:
    breakdown = calculate_footprint(user_inputs)
    st.session_state.last_breakdown = breakdown
    st.session_state.history.append(breakdown)

breakdown = st.session_state.get("last_breakdown")

# ---------------------------------------------------------------
# ML prediction helper
# ---------------------------------------------------------------
def predict_class_ml(inputs):
    if model_bundle is None:
        return None, None
    model = model_bundle["model"]
    encoders = model_bundle["encoders"]
    features = model_bundle["features"]

    row = {}
    for f in features:
        row[f] = inputs[f]
    df_row = pd.DataFrame([row])
    for col, le in encoders.items():
        df_row[col] = le.transform(df_row[col])
    pred = model.predict(df_row)[0]
    proba = model.predict_proba(df_row).max()
    return pred, proba

# ---------------------------------------------------------------
# PAGE: Dashboard
# ---------------------------------------------------------------
if page == "📊 Dashboard":
    st.title("🌍 EcoTrack AI — Carbon Footprint Dashboard")
    st.write(
        "Estimate your annual carbon footprint, see an AI-predicted footprint "
        "category, and get personalized reduction tips — supporting **SDG 13: Climate Action**."
    )

    if breakdown is None:
        st.info("👈 Fill in your lifestyle data in the sidebar and click **Calculate My Footprint** to get started.")
    else:
        total = breakdown["Total"]
        rule_class = classify_footprint(total)
        ml_class, ml_conf = predict_class_ml(user_inputs)

        col1, col2, col3 = st.columns(3)
        col1.metric("Estimated Annual Footprint", f"{total:,.0f} kg CO2e")
        col2.metric("Footprint Category (rule-based)", rule_class)
        if ml_class:
            col3.metric("AI Model Prediction", ml_class, f"{ml_conf*100:.0f}% confidence")

        st.success(generate_summary_message(total, rule_class))

        st.markdown("### Emissions Breakdown by Category")
        chart_data = {k: v for k, v in breakdown.items() if k != "Total"}
        df_chart = pd.DataFrame({"Category": list(chart_data.keys()), "kg CO2e/year": list(chart_data.values())})

        c1, c2 = st.columns([1.2, 1])
        with c1:
            fig_pie = px.pie(df_chart, names="Category", values="kg CO2e/year", hole=0.45,
                              color_discrete_sequence=px.colors.sequential.Greens_r)
            fig_pie.update_layout(margin=dict(t=10, b=10))
            st.plotly_chart(fig_pie, use_container_width=True)
        with c2:
            fig_bar = px.bar(df_chart.sort_values("kg CO2e/year"), x="kg CO2e/year", y="Category",
                              orientation="h", color="kg CO2e/year",
                              color_continuous_scale="Greens")
            fig_bar.update_layout(margin=dict(t=10, b=10), showlegend=False)
            st.plotly_chart(fig_bar, use_container_width=True)

        st.markdown("### 🌎 How You Compare")
        bench_df = pd.DataFrame({"Profile": list(BENCHMARKS.keys()) + ["You"],
                                  "kg CO2e/year": list(BENCHMARKS.values()) + [total]})
        fig_bench = px.bar(bench_df, x="Profile", y="kg CO2e/year", color="Profile",
                            color_discrete_sequence=px.colors.qualitative.Set2)
        fig_bench.update_layout(showlegend=False, margin=dict(t=10, b=10))
        st.plotly_chart(fig_bench, use_container_width=True)

        st.markdown("### 💡 AI-Powered Recommendations")
        recs = get_recommendations(breakdown)
        for r in recs:
            with st.expander(f"**{r['category']}** — {r['annual_kg_co2e']:,.0f} kg CO2e/year"):
                for tip in r["tips"]:
                    st.markdown(f"- {tip}")

# ---------------------------------------------------------------
# PAGE: AI Advisor Chat
# ---------------------------------------------------------------
elif page == "🤖 AI Advisor Chat":
    st.title("🤖 Climate Action AI Advisor")
    st.write("Ask questions about carbon footprints, climate action, or how to reduce your emissions.")

    if "chat_log" not in st.session_state:
        st.session_state.chat_log = []

    user_q = st.chat_input("Ask me about reducing your carbon footprint...")
    if user_q:
        response = chatbot.respond(user_q)
        st.session_state.chat_log.append(("user", user_q))
        st.session_state.chat_log.append(("bot", response["answer"]))

    for role, text in st.session_state.chat_log:
        with st.chat_message("user" if role == "user" else "assistant"):
            st.write(text)

    st.markdown("---")
    st.caption("Try asking: *'How can I reduce my carbon footprint?'* or *'What is SDG 13?'*")

# ---------------------------------------------------------------
# PAGE: History & Goals
# ---------------------------------------------------------------
elif page == "📈 History & Goals":
    st.title("📈 Your Footprint History & Goal Tracking")

    if not st.session_state.history:
        st.info("No calculations yet. Go to the Dashboard and calculate your footprint first.")
    else:
        hist_df = pd.DataFrame(st.session_state.history)
        hist_df["Entry"] = range(1, len(hist_df) + 1)
        fig = px.line(hist_df, x="Entry", y="Total", markers=True,
                      title="Footprint Trend Across Your Calculations")
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 🎯 Set a Reduction Goal")
        current = hist_df["Total"].iloc[-1]
        goal = st.slider("Target annual footprint (kg CO2e)", 500, int(current), int(current * 0.8))
        reduction_needed = current - goal
        pct = (reduction_needed / current) * 100 if current else 0
        st.write(f"To hit your goal, you need to cut **{reduction_needed:,.0f} kg CO2e/year** "
                 f"(**{pct:.0f}%** reduction) from your latest footprint.")
        st.progress(min(1.0, goal / current) if current else 0)

        st.markdown("### Raw History")
        st.dataframe(hist_df.drop(columns=["Entry"]), use_container_width=True)

# ---------------------------------------------------------------
# PAGE: About
# ---------------------------------------------------------------
elif page == "ℹ️ About":
    st.title("ℹ️ About EcoTrack AI")
    st.markdown("""
**EcoTrack AI** is a prototype AI solution built for **SDG 13: Climate Action**.

**Problem:** Most individuals have little visibility into how their daily choices
(transport, electricity, diet, waste) translate into greenhouse gas emissions, so they
don't know where to focus effort to reduce their impact.

**Solution:** EcoTrack AI combines:
- A rule-based **carbon calculator** using published emission factors
- A trained **Random Forest ML model** that classifies a user's footprint band and
  reports which lifestyle factor matters most (feature importance)
- A **recommendation engine** that prioritizes tips by the user's largest emission source
- An **NLP chatbot** (TF-IDF + cosine similarity) for climate Q&A
- **Interactive dashboards** for visualization, benchmarking, and goal tracking

Built with Python, Streamlit, scikit-learn, Plotly, and Pandas.
""")
