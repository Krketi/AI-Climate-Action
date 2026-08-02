# 🌍 EcoTrack AI — Personal Carbon Footprint Tracker & Reduction Advisor

**SDG 13: Climate Action**

EcoTrack AI is an AI-powered web application that estimates a person's annual
carbon footprint from their everyday lifestyle choices, classifies it using a
trained machine learning model, and delivers personalized, prioritized advice
on how to reduce it — all through an interactive dashboard and a built-in
NLP chatbot.

## 🌱 Problem

Most individuals have no simple way to see how their daily choices — commuting,
electricity use, diet, waste — translate into greenhouse gas emissions. Without
that visibility, people don't know which single change would reduce their
carbon footprint the most, so climate-friendly behavior change is slow and
unfocused.

## 🎯 Objective

Give individuals an instant, personalized, data-driven picture of their carbon
footprint and concrete, prioritized actions to reduce it — making climate
action tangible at the individual level.

## 🚀 Features

| Feature | Description |
|---|---|
| **Carbon Calculator** | Computes annual CO2e emissions across transport, electricity, cooking gas, diet, waste, and air travel using published emission factors. |
| **AI Footprint Classifier** | A trained `RandomForestClassifier` (scikit-learn, 88% test accuracy) predicts the user's footprint band (Low/Moderate/High/Very High) and confidence score. |
| **Interactive Dashboard** | Pie chart & bar chart breakdown by category, plus a benchmark comparison against national/global averages, built with Plotly. |
| **AI Recommendation Engine** | Ranks the user's largest emission sources and surfaces tailored reduction tips for each. |
| **NLP Chatbot** | A TF-IDF + cosine-similarity chatbot (scikit-learn) answers free-text climate questions — fully offline, no external API key required. |
| **History & Goal Tracking** | Tracks footprint calculations over time and lets users set a reduction target with progress tracking. |

## 🛠️ Technology Stack

- **Language:** Python 3
- **Web Framework / UI:** Streamlit
- **Machine Learning:** scikit-learn (RandomForestClassifier)
- **NLP:** TF-IDF vectorization + cosine similarity (scikit-learn)
- **Data & Visualization:** Pandas, Plotly
- **Model Persistence:** Joblib

## 📂 Project Structure

```
ecotrack-ai/
├── app.py                     # Main Streamlit application
├── emission_factors.py        # Reference CO2e emission factors
├── carbon_calculator.py       # Core footprint calculation logic
├── recommendation_engine.py   # Rule-based AI recommendation engine
├── chatbot.py                 # TF-IDF NLP chatbot
├── generate_training_data.py  # Synthetic dataset generator
├── train_model.py             # ML model training script
├── footprint_model.pkl        # Trained model (generated)
├── training_data.csv          # Training dataset (generated)
├── requirements.txt
├── screenshots/                # App screenshots
└── README.md
```

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd ecotrack-ai

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Regenerate training data & retrain the model
python generate_training_data.py
python train_model.py

# 4. Launch the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## 🤖 How the AI Works

1. **Data generation:** `generate_training_data.py` creates 4,000 synthetic
   household lifestyle profiles and computes each one's true footprint using
   the same emission-factor formulas as the live app.
2. **Model training:** `train_model.py` trains a `RandomForestClassifier` to
   predict the footprint band directly from raw lifestyle inputs, and reports
   feature importances — showing which factor (e.g. electricity use) drives
   footprint the most.
3. **Inference in the app:** when a user submits their data, the app both
   (a) computes their exact footprint via the rule-based calculator and
   (b) asks the trained model to classify and score their footprint band,
   giving a transparent, explainable AI-assisted estimate.
4. **Recommendations:** the top contributing categories (from the calculator)
   are matched against a curated tip library and shown ranked by impact.
5. **Chatbot:** user questions are vectorized with TF-IDF and matched via
   cosine similarity against a climate-action knowledge base.

## 👥 Target Users

- Individuals and households wanting to understand and reduce their carbon
  footprint
- Students and educators exploring climate literacy tools
- Organizations running sustainability awareness campaigns

## 🔭 Future Scope

- Connect to real utility bill / smart meter APIs for automatic data entry
- Add a mobile app (React Native / Flutter) version
- Replace the TF-IDF chatbot with a fine-tuned LLM for richer conversation
- Add social/community leaderboards and group challenges
- Integrate real-time regional emission factors (grid carbon intensity APIs)
- Track footprint over time per-user with authentication and cloud storage
- Add carbon offset marketplace integration

## 📄 License

This project was built as an academic prototype for an SDG-focused AI course
project.
