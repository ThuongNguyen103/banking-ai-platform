import pandas as pd

import pandas as pd


DATE_COLUMNS = [
    "CLIENT_CREATE_DATE",
    "DATE_OF_BIRTH",
    "IB_REGISTER_DATE",
    "TRANS_DATE",
    "ACTIVITY_DATE",
    "MONTH"
]


def optimize_memory(df):

    for col in df.columns:

        col_type = df[col].dtype

        # SKIP DATE COLUMNS
        if col in DATE_COLUMNS:
            continue

        # NUMERIC
        if col_type != object and str(col_type) != "category":

            c_min = df[col].min()
            c_max = df[col].max()

            # INTEGER
            if str(col_type).startswith("int"):

                if c_min >= 0:

                    if c_max < 255:
                        df[col] = df[col].astype("uint8")

                    elif c_max < 65535:
                        df[col] = df[col].astype("uint16")

                    elif c_max < 4294967295:
                        df[col] = df[col].astype("uint32")

                else:

                    if c_min > -128 and c_max < 127:
                        df[col] = df[col].astype("int8")

                    elif c_min > -32768 and c_max < 32767:
                        df[col] = df[col].astype("int16")

                    else:
                        df[col] = df[col].astype("int32")

            # FLOAT
            else:

                df[col] = pd.to_numeric(
                    df[col],
                    downcast="float"
                )

        # OBJECT → CATEGORY
        else:

            ratio = df[col].nunique() / len(df)

            # IMPORTANT:
            # do not convert date-like columns
            if ratio < 0.5:

                # CHECK DATE-LIKE
                if (
                    "DATE" not in col.upper()
                    and "MONTH" not in col.upper()
                ):

                    df[col] = df[col].astype(
                        "category"
                    )

    return df


def remove_unnamed_columns(df):

    unnamed_cols = [
        col
        for col in df.columns
        if "Unnamed" in col
    ]

    return df.drop(columns=unnamed_cols)


def load_csv(path):

    print(f"Loading: {path}")

    df = pd.read_csv(
        path,
        low_memory=False
    )

    df = remove_unnamed_columns(df)

    df = optimize_memory(df)

    print(f"Done: {path}")

    return df


def load_datasets():

    datasets = {

        "customer":
        load_csv(
            "data/raw/Data_Customer.csv"
        ),

        "transaction":
        load_csv(
            "data/raw/Data_Transaction.csv"
        ),

        "activity":
        load_csv(
            "data/raw/Data_Activity.csv"
        ),

        "deposit":
        load_csv(
            "data/raw/Data_Deposit.csv"
        ),

        "lending":
        load_csv(
            "data/raw/Data_Lending.csv"
        ),

        "card":
        load_csv(
            "data/raw/Data_Card.csv"
        )
    }

    return datasets