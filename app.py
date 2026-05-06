import streamlit as st
import pandas as pd
import joblib

from utils.prediction import predict
from utils.explainability import get_shap_values
from components.charts import correlation_heatmap, feature_distribution, churn_vs_defect, experience_vs_defect
from components.insights import show_insights
from utils.preprocessing import FEATURE_COLUMNS

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Bug Risk AI Platform",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("data/sample_dataset.csv")

# ---------------- LOAD MODEL METRICS ----------------
metrics = joblib.load("models/model_metrics.pkl")

# ---------------- MODERN UI ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: #e2e8f0;
    font-family: 'Segoe UI';
}

h1, h2, h3 {
    color: #38bdf8;
}

div[data-testid="metric-container"] {
    background: rgba(30, 41, 59, 0.6);
    border-radius: 12px;
    padding: 15px;
    border: 1px solid rgba(148,163,184,0.2);
}

.stButton>button {
    background: linear-gradient(90deg,#3b82f6,#8b5cf6);
    color: white;
    border-radius: 10px;
    border: none;
    padding: 8px 14px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- MODEL SELECTION ----------------
st.sidebar.title("⚙️ Model Control")

model_choice = st.sidebar.selectbox(
    "Select Model",
    ["random_forest", "xgboost", "logistic_regression"]
)

# ---------------- LOAD MODEL ----------------
model = joblib.load(f"models/{model_choice}.pkl")

# ---------------- TABS ----------------
tabs = st.tabs([
    "📌 Overview",
    "📊 Analysis",
    "🤖 Prediction",
    "📈 Model Insights",
    "🔥 Explainability"
])

# =====================================================
# 📌 OVERVIEW (REAL BUSINESS DASHBOARD)
# =====================================================
with tabs[0]:
    st.title("📌 System Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Modules", len(df))
    col2.metric("Defect Rate", f"{df['defect'].mean()*100:.2f}%")
    col3.metric(
        "High Risk Modules",
        (df["cyclomatic_complexity"] > 10).sum()
    )

    st.markdown("### 🔥 Key Insights")
    st.info("High churn + low test coverage → major defect driver")
    st.info("Complex modules significantly increase bug probability")
    st.info("Developer experience reduces risk exposure")

    st.markdown("### 📊 Defect Distribution")
    st.bar_chart(df["defect"].value_counts())

# =====================================================
# 📊 ANALYSIS (REAL DATA INSIGHTS)
# =====================================================
with tabs[1]:
    st.title("📊 Data Analysis")

    correlation_heatmap(df)

    feature_distribution(df, "code_churn")
    churn_vs_defect(df)
    experience_vs_defect(df)

    show_insights(df)

# =====================================================
# 🤖 PREDICTION (REAL MODEL)
# =====================================================
with tabs[2]:
    st.title("🤖 Bug Risk Prediction")

    st.write("Enter module features:")

    input_data = {}

    cols = st.columns(3)

    for i, feature in enumerate(FEATURE_COLUMNS):
        with cols[i % 3]:
            input_data[feature] = st.number_input(feature, value=0.0)

    if st.button("Predict Risk"):
        pred, risk, severity = predict(model_choice, input_data)

        st.success(f"Prediction: {'DEFECT' if pred else 'CLEAN'}")
        st.metric("Risk Score", f"{risk}%")
        st.warning(f"Severity: {severity}")

# =====================================================
# 📈 MODEL INSIGHTS (NO DUPLICATION ANYMORE)
# =====================================================
with tabs[3]:
    st.title("📈 Model Performance")

    m = metrics[model_choice]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", round(m["accuracy"], 3))
    col2.metric("Precision", round(m["precision"], 3))
    col3.metric("Recall", round(m["recall"], 3))
    col4.metric("F1 Score", round(m["f1"], 3))

    st.markdown("### 🏆 All Models Comparison")
    st.dataframe(metrics)

# =====================================================
# 🔥 EXPLAINABILITY (SHAP FIXED TAB)
# =====================================================
with tabs[4]:
 
 if st.button("Generate SHAP Explanation"):

    try:
        sample = df.drop(columns=["defect"]).sample(50)

        shap_values, sample = get_shap_values(model, sample)

        st.success("SHAP generated successfully")

        import pandas as pd

        importance = abs(shap_values).mean(axis=0)

        st.bar_chart(
            pd.DataFrame(
                importance,
                index=sample.columns
            )
        )

    except Exception as e:
        st.error("SHAP failed safely (model wrapper issue handled)")