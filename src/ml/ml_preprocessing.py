import pandas as pd
import numpy as np

from sklearn.preprocessing import (
    StandardScaler,
    LabelEncoder
)


def prepare_ml_dataset(df):

    df = df.copy()

    # =========================
    # DROP ID
    # =========================

    customer_ids = df[
        "CUSTOMER_NUMBER"
    ]

    X = df.drop(
        columns=["CUSTOMER_NUMBER"]
    )

    # =========================
    # ENCODE CATEGORICAL
    # =========================

    categorical_cols = X.select_dtypes(
        include=["object", "category"]
    ).columns

    encoders = {}

    for col in categorical_cols:

        le = LabelEncoder()

        X[col] = le.fit_transform(
            X[col].astype(str)
        )

        encoders[col] = le

    # =========================
    # SCALE
    # =========================

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    X_scaled = pd.DataFrame(
        X_scaled,
        columns=X.columns
    )

    return {

        "customer_ids": customer_ids,
        "X": X,
        "X_scaled": X_scaled,
        "scaler": scaler,
        "encoders": encoders
    }