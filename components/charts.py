import plotly.express as px
import streamlit as st


# ---------------- HEATMAP ----------------
def correlation_heatmap(df):

    fig = px.imshow(
        df.corr(numeric_only=True),
        text_auto=True,
        color_continuous_scale="RdBu_r"
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- FEATURE DISTRIBUTION ----------------
def feature_distribution(df, feature):

    fig = px.histogram(
        df,
        x=feature,
        color="defect",
        barmode="overlay",
        opacity=0.7
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- CHURN VS DEFECT (FIXED) ----------------
def churn_vs_defect(df):

    fig = px.scatter(
        df,
        x="code_churn",
        y="defect",
        color="defect",
        opacity=0.7
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- EXPERIENCE VS DEFECT ----------------
def experience_vs_defect(df):

    fig = px.box(
        df,
        x="defect",
        y="developer_experience_years",
        color="defect"
    )

    st.plotly_chart(fig, use_container_width=True)