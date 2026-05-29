import pandas as pd
import numpy as np


def build_financial_features(
    deposit_df,
    lending_df,
    card_df
):

    print(
        "Building financial intelligence..."
    )

    # =========================
    # DEPOSIT
    # =========================

    deposit_features = (
        deposit_df.groupby(
            "CUSTOMER_NUMBER"
        ).agg({

            "AVG_CA_BALANCE": "mean",
            "AVG_TD_BALANCE": "mean"

        })
    )

    # =========================
    # LENDING
    # =========================

    lending_features = (
        lending_df.groupby(
            "CUSTOMER_NUMBER"
        ).agg({

            "AVG_LOAN_AMOUNT": "mean",
            "OVERDUE_LENDING": "mean"

        })
    )

    # =========================
    # CARD
    # =========================

    card_features = (
        card_df.groupby(
            "CUSTOMER_NUMBER"
        ).agg({

            "LIMIT_AMT_CREDIT": "mean",

            "OUTSTANDING_BAL_CREDIT":
            "mean"

        })
    )

    # =========================
    # MERGE
    # =========================

    features = deposit_features.join(
        lending_features,
        how="outer"
    )

    features = features.join(
        card_features,
        how="outer"
    )

    # =========================
    # FINANCIAL HEALTH
    # =========================

    features["credit_utilization_ratio"] = (

        features[
            "OUTSTANDING_BAL_CREDIT"
        ]
        /
        (
            features[
                "LIMIT_AMT_CREDIT"
            ] + 1
        )

    )

    features["loan_to_balance_ratio"] = (

        features[
            "AVG_LOAN_AMOUNT"
        ]
        /
        (
            features[
                "AVG_CA_BALANCE"
            ] + 1
        )

    )

    features["financial_health_score"] = (

        (
            features[
                "AVG_CA_BALANCE"
            ].fillna(0)

            +

            features[
                "AVG_TD_BALANCE"
            ].fillna(0)
        )

        /

        (
            features[
                "AVG_LOAN_AMOUNT"
            ].fillna(0)

            + 1
        )

    )

    features = features.reset_index()

    print(
        "Financial intelligence done."
    )

    return features