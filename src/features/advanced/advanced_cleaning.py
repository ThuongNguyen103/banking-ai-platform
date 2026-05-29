import pandas as pd
import numpy as np


def clean_transaction_advanced(df):

    df = df.copy()

    # REMOVE NEGATIVE AMOUNT
    df = df[
        df["TRANS_AMOUNT"] >= 0
    ]

    # REMOVE EXTREME OUTLIERS
    q99 = df["TRANS_AMOUNT"].quantile(
        0.999
    )

    df["is_extreme_transaction"] = (
        df["TRANS_AMOUNT"] > q99
    ).astype("uint8")

    # NIGHT FLAG
    df["is_night_transaction"] = (

        (df["TRANS_HOUR"] <= 5)
        |
        (df["TRANS_HOUR"] >= 23)

    ).astype("uint8")

    # WEEKEND FLAG
    df["is_weekend_transaction"] = (

        df["DAY_OF_WEEK"].isin([
            "Saturday",
            "Sunday",
            "Sat",
            "Sun"
        ])

    ).astype("uint8")

    return df