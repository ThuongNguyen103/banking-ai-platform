import streamlit as st


def render_customer_card(row):

    st.markdown("---")

    st.subheader(
        f"Customer {row['CUSTOMER_NUMBER']}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(

        "Risk Score",

        round(row["risk_score"], 4)
    )

    col2.metric(

        "Engagement",

        round(
            row["engagement_score"],
            2
        )
    )

    col3.metric(

        "Persona",

        int(row["persona_cluster"])
    )

    st.write(
        "### AI Explanations"
    )

    for exp in row[
        "risk_explanations"
    ]:

        st.warning(exp)

    st.write(
        "### Behavioral Signals"
    )

    st.write({

        "Night Ratio":
        row[
            "night_transaction_ratio"
        ],

        "Unique Devices":
        row["unique_devices"],

        "Proxy Usage":
        row[
            "proxy_usage_ratio"
        ],

        "Transaction CV":
        row[
            "transaction_amount_cv"
        ]
    })

    st.write(
        "### Product Recommendation"
    )

    st.success(
        row[
            "recommended_product"
        ]
    )