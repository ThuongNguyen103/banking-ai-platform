import pandas as pd


def build_deposit_features(df):

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = grouped.agg({

        "AVG_CA_BALANCE": [
            "mean",
            "max"
        ],

        "AVG_TD_BALANCE": [
            "mean",
            "max"
        ],

        "COUNT_CA_ACCT": [
            "max"
        ],

        "COUNT_TD_ACCT": [
            "max"
        ]
    })

    features.columns = [

        "_".join(col).strip()

        for col in features.columns.values
    ]

    features = features.reset_index()

    return features