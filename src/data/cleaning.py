import pandas as pd


def clean_customer(df):

    date_cols = [
        "CLIENT_CREATE_DATE",
        "DATE_OF_BIRTH",
        "IB_REGISTER_DATE"
    ]

    for col in date_cols:

        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )

    # FORCE datetime
    for col in date_cols:

        df[col] = pd.to_datetime(
            df[col]
        )

    df["is_digital_user"] = (
        df["IB_REGISTER_DATE"]
        .notnull()
        .astype("uint8")
    )

    df["sms_registered"] = (
        df["SMS"]
        .notnull()
        .astype("uint8")
    )

    return df


def clean_transaction(df):

    df["TRANS_DATE"] = pd.to_datetime(
        df["TRANS_DATE"],
        errors="coerce"
    )

    df["TRANS_AMOUNT"] = pd.to_numeric(
        df["TRANS_AMOUNT"],
        errors="coerce"
    )

    return df


def clean_activity(df):

    df["ACTIVITY_DATE"] = pd.to_datetime(
        df["ACTIVITY_DATE"],
        errors="coerce"
    )

    return df


def clean_deposit(df):

    df["MONTH"] = pd.to_datetime(
        df["MONTH"],
        errors="coerce"
    )

    return df


def clean_lending(df):

    df["MONTH"] = pd.to_datetime(
        df["MONTH"],
        errors="coerce"
    )

    return df


def clean_card(df):

    df["MONTH"] = pd.to_datetime(
        df["MONTH"],
        errors="coerce"
    )

    return df