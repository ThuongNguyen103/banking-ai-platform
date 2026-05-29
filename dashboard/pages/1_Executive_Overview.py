import streamlit as st
import pandas as pd
import plotly.express as px

from dashboard.components.filters import *

from dashboard.components.metrics import *


st.set_page_config(

    page_title="Executive Overview",

    layout="wide"
)

st.title(
    "🏦 Executive Banking Intelligence"
)

# =====================================
# LOAD
# =====================================

df = pd.read_parquet(

    "data/output/explainable_ai_table.parquet"
)

# =====================================
# FILTERS
# =====================================

filtered_df = apply_global_filters(
    df
)

# =====================================
# METRICS
# =====================================

render_metrics(filtered_df)

# =====================================
# RISK DISTRIBUTION
# =====================================

st.subheader(
    "Risk Distribution"
)

fig = px.histogram(

    filtered_df,

    x="risk_score",

    nbins=50
)

st.plotly_chart(

    fig,

    use_container_width=True
)

# =====================================
# PERSONA DISTRIBUTION
# =====================================

st.subheader(
    "Persona Distribution"
)

persona_counts = (

    filtered_df[
        "persona_cluster"
    ]

    .value_counts()

    .reset_index()
)

persona_counts.columns = [

    "cluster",
    "count"
]

fig2 = px.bar(

    persona_counts,

    x="cluster",

    y="count"
)

st.plotly_chart(

    fig2,

    use_container_width=True
)