import pandas as pd
import numpy as np


def build_behavior_features(df):

    print(
        "Building behavioral features..."
    )

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = pd.DataFrame()

    # =========================
    # TRANSACTION TIME PATTERN
    # =========================

    features["avg_transaction_hour"] = (
        grouped["TRANS_HOUR"].mean()
    )

    features["std_transaction_hour"] = (
        grouped["TRANS_HOUR"].std()
    )

    # =========================
    # AMOUNT BEHAVIOR
    # =========================

    features["transaction_amount_cv"] = (

        grouped["TRANS_AMOUNT"].std()
        /
        grouped["TRANS_AMOUNT"].mean()

    )

    # =========================
    # NIGHT ACTIVITY
    # =========================

    features[
        "behavior_night_transaction_ratio"
    ] = (

        grouped["is_night_transaction"]
        .mean()

    )

    # =========================
    # EXTREME TRANSACTION
    # =========================

    features["extreme_transaction_ratio"] = (

        grouped["is_extreme_transaction"]
        .mean()

    )

    # =========================
    # UNIQUE ACTIVE DAYS
    # =========================

    active_days = grouped[
        "TRANS_DATE"
    ].nunique()

    features["active_transaction_days"] = (
        active_days
    )

    # =========================
    # AVG DAILY TRANSACTION
    # =========================

    total_transactions = grouped[
        "TRANS_NO"
    ].sum()

    features["avg_daily_transactions"] = (

        total_transactions
        /
        active_days

    )

    features = features.reset_index()

    print(
        "Behavioral features done."
    )

    return features