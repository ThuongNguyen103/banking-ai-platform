import pandas as pd
import numpy as np


def build_risk_features(df):

    print(
        "Building risk features..."
    )

    features = pd.DataFrame()

    features["CUSTOMER_NUMBER"] = df[
        "CUSTOMER_NUMBER"
    ]

    # =========================
    # RISK SCORE
    # =========================

    features["risk_score"] = (

        df[
            "behavior_night_transaction_ratio"
        ]
        * 0.25

        +

        df["proxy_usage_ratio"]
        * 0.25

        +

        df["extreme_transaction_ratio"]
        * 0.25

        +

        (
            df["credit_utilization_ratio"]
            > 0.8
        ).astype(int)
        * 0.25
    )

    # =========================
    # ENGAGEMENT SCORE
    # =========================

    features["engagement_score"] = (

        df["activity_count"]
        * 0.4

        +

        df["avg_daily_transactions"]
        * 0.3

        +

        df["is_digital_user"]
        * 0.3

    )

    print(
        "Risk features done."
    )

    return features