import streamlit as st


def render_metrics(df):

    total_customers = len(df)

    high_risk = (
        df["is_high_risk"].sum()
    )

    avg_risk = (
        df["risk_score"].mean()
    )

    avg_engagement = (
        df["engagement_score"].mean()
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(

        "Customers",

        f"{total_customers:,}"
    )

    col2.metric(

        "High Risk",

        f"{high_risk:,}"
    )

    col3.metric(

        "Avg Risk",

        round(avg_risk, 4)
    )

    col4.metric(

        "Engagement",

        round(avg_engagement, 2)
    )