import streamlit as st
import pandas as pd

from dashboard.components.customer_card import *


st.title(
    "🧠 Customer 360 Intelligence"
)

df = pd.read_parquet(

    "data/output/explainable_ai_table.parquet"
)

# =====================================
# SEARCH
# =====================================

customer_id = st.number_input(

    "Search Customer",

    value=int(
        df.iloc[0][
            "CUSTOMER_NUMBER"
        ]
    )
)

customer = df[

    df["CUSTOMER_NUMBER"]
    == customer_id
]

if len(customer) > 0:

    render_customer_card(
        customer.iloc[0]
    )

else:

    st.error(
        "Customer not found"
    )