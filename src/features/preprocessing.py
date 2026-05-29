import pandas as pd
import numpy as np

DROP_COLUMNS = [

    "Device_ID_Hash_nunique",
    "Device_OS_nunique",
    "Merchant_ID_Masked_nunique",
    "Beneficiary_CUSTOMER_NUMBER_nunique"
]

def preprocess_features(df):

    df = df.copy()

    # =========================
    # NUMERIC COLUMNS
    # =========================

    numeric_cols = df.select_dtypes(
        include=[
            "int",
            "int8",
            "int16",
            "int32",
            "uint8",
            "uint16",
            "uint32",
            "float",
            "float32",
            "float64"
        ]
    ).columns

    # EXCLUDE CUSTOMER ID
    numeric_cols = [

        col for col in numeric_cols

        if col != "CUSTOMER_NUMBER"
    ]

    # FILL NUMERIC NaN
    for col in numeric_cols:

        df[col] = df[col].fillna(0)

    # =========================
    # CATEGORICAL COLUMNS
    # =========================

    categorical_cols = df.select_dtypes(
        include=[
            "object",
            "category"
        ]
    ).columns

    for col in categorical_cols:

        df[col] = df[col].astype(str)

        df[col] = df[col].fillna(
            "UNKNOWN"
        )

    existing_drop_cols = [

        col for col in DROP_COLUMNS

        if col in df.columns
    ]

    df = df.drop(
        columns=existing_drop_cols
    )
    return df