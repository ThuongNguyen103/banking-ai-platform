import streamlit as st
import pandas as pd

from dashboard.components.filters import *

from dashboard.components.customer_card import *


st.title(
    "🚨 Fraud Intelligence"
)

df = pd.read_parquet(

    "data/output/explainable_ai_table.parquet"
)

filtered_df = apply_global_filters(
    df
)

# =====================================
# SORT BY RISK
# =====================================

high_risk_df = (

    filtered_df

    .sort_values(

        by="risk_score",

        ascending=False
    )
)

# =====================================
# TOP ANOMALIES
# =====================================

st.subheader(
    "Top Suspicious Customers"
)

top_n = st.slider(

    "Number of customers",

    5,
    100,
    20
)

for _, row in (

    high_risk_df

    .head(top_n)

    .iterrows()
):

    render_customer_card(row)