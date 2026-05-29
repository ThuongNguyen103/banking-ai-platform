import pandas as pd
import numpy as np


def build_transaction_features(df):

    print("Building transaction features...")

    df = df.copy()

    # NIGHT TRANSACTION
    df["is_night"] = (
        (df["TRANS_HOUR"] <= 5)
        |
        (df["TRANS_HOUR"] >= 23)
    ).astype("uint8")

    # WEEKEND
    df["is_weekend"] = df[
        "DAY_OF_WEEK"
    ].isin([
        "Saturday",
        "Sunday",
        "Sat",
        "Sun"
    ]).astype("uint8")

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = grouped.agg({

        "TRANS_AMOUNT": [
            "mean",
            "max",
            "std",
            "sum",
            "median"
        ],

        "TRANS_NO": [
            "sum",
            "mean"
        ],

        "is_night": [
            "mean"
        ],

        "is_weekend": [
            "mean"
        ],

        "Device_ID_Hash": [
            "nunique"
        ],

        "Device_OS": [
            "nunique"
        ],

        "Merchant_ID_Masked": [
            "nunique"
        ],

        "Beneficiary_CUSTOMER_NUMBER": [
            "nunique"
        ]
    })

    # FLATTEN COLUMN
    features.columns = [

        "_".join(col).strip()

        for col in features.columns.values
    ]

    features = features.reset_index()

    # RENAME
    features = features.rename(columns={

        "TRANS_AMOUNT_mean":
        "avg_transaction_amount",

        "TRANS_AMOUNT_max":
        "max_transaction_amount",

        "TRANS_AMOUNT_std":
        "std_transaction_amount",

        "TRANS_AMOUNT_sum":
        "total_transaction_amount",

        "TRANS_AMOUNT_median":
        "median_transaction_amount",

        "TRANS_NO_sum":
        "total_transaction_count",

        "TRANS_NO_mean":
        "avg_transaction_count",

        "is_night_mean":
        "night_transaction_ratio",

        "is_weekend_mean":
        "weekend_transaction_ratio"
    })

    print("Transaction features done.")

    return features