import pandas as pd

def build_card_features(df):

    grouped = df.groupby("CUSTOMER_NUMBER")

    features = pd.DataFrame()

    features["credit_card_count"] = grouped[
        "COUNT_CREDITCARD"
    ].max()

    features["debit_card_count"] = grouped[
        "COUNT_DEBITCARD"
    ].max()

    features = features.reset_index()

    return features