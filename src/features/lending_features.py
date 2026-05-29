import pandas as pd

def build_lending_features(df):

    grouped = df.groupby("CUSTOMER_NUMBER")

    features = pd.DataFrame()

    features["avg_loan_amount"] = grouped[
        "AVG_LOAN_AMOUNT"
    ].mean()

    features["loan_account_count"] = grouped[
        "COUNT_OF_LOAN"
    ].max()

    features = features.reset_index()

    return features