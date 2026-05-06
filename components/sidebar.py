import streamlit as st

def render_sidebar():
    st.sidebar.markdown("## ⚙️ AI Bug Predictor")

    menu = st.sidebar.radio(
        "Navigation",
        ["Overview", "Visual Analysis", "Prediction", "Dataset", "Model Insights"]
    )

    uploaded_file = st.sidebar.file_uploader(
        "📁 Upload Dataset",
        type=["csv"]
    )

    st.sidebar.markdown("---")
    st.sidebar.info("🚀 Intelligent Software Quality Analytics")

    return menu, uploaded_file