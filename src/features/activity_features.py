import pandas as pd


def build_activity_features(df):

    print("Building activity features...")

    df = df.copy()

    df["night_activity"] = (

        (df["ACTIVITY_HOUR"] <= 5)
        |
        (df["ACTIVITY_HOUR"] >= 23)

    ).astype("uint8")

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = grouped.agg({

        "ACTIVITY_NO": [
            "count"
        ],

        "ACTIVITY_NAME": [
            "nunique"
        ],

        "ACTIVITY_HOUR": [
            "mean"
        ],

        "night_activity": [
            "mean"
        ]
    })

    features.columns = [

        "_".join(col).strip()

        for col in features.columns.values
    ]

    features = features.reset_index()

    features = features.rename(columns={

        "ACTIVITY_NO_count":
        "activity_count",

        "ACTIVITY_NAME_nunique":
        "unique_activity_types",

        "ACTIVITY_HOUR_mean":
        "avg_activity_hour",

        "night_activity_mean":
        "night_activity_ratio"
    })

    print("Activity features done.")

    return features