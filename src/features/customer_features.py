import pandas as pd


def build_customer_features(df):

    today = pd.Timestamp.today()

    features = pd.DataFrame()

    features["CUSTOMER_NUMBER"] = df[
        "CUSTOMER_NUMBER"
    ]

    # AGE
    features["age"] = df["AGE"]

    # TENURE
    features["customer_tenure_days"] = (
        today - df["CLIENT_CREATE_DATE"]
    ).dt.days

    # DIGITAL
    features["is_digital_user"] = (
        df["is_digital_user"]
    )

    # SMS
    features["sms_registered"] = (
        df["sms_registered"]
    )

    # CATEGORICAL
    features["gender"] = df["CLIENT_SEX"]

    features["occupation_group"] = df[
        "Occupation_Group"
    ]

    features["education_level"] = df[
        "Education_Level"
    ]

    features["marital_status"] = df[
        "Marital_Status"
    ]

    return features