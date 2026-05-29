import streamlit as st


def apply_global_filters(df):

    st.sidebar.title(
        "Global Filters"
    )

    # =========================
    # RISK FILTER
    # =========================

    risk_range = st.sidebar.slider(

        "Risk Score Range",

        float(df["risk_score"].min()),

        float(df["risk_score"].max()),

        (

            float(df["risk_score"].min()),

            float(df["risk_score"].max())
        )
    )

    # =========================
    # PERSONA FILTER
    # =========================

    persona_options = sorted(

        df["persona_cluster"]

        .unique()
    )

    selected_personas = (

        st.sidebar.multiselect(

            "Persona Clusters",

            persona_options,

            default=persona_options
        )
    )

    # =========================
    # PRODUCT FILTER
    # =========================

    product_options = sorted(

        df["recommended_product"]

        .unique()
    )

    selected_products = (

        st.sidebar.multiselect(

            "Recommended Products",

            product_options,

            default=product_options
        )
    )

    # =========================
    # FILTERING
    # =========================

    filtered_df = df[

        (df["risk_score"] >= risk_range[0]) &

        (df["risk_score"] <= risk_range[1]) &

        (df["persona_cluster"].isin(
            selected_personas
        )) &

        (df["recommended_product"].isin(
            selected_products
        ))
    ]

    return filtered_df