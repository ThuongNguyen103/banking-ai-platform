import pandas as pd


def build_network_features(df):

    print(
        "Building network features..."
    )

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = pd.DataFrame()

    # UNIQUE BENEFICIARIES
    features["unique_beneficiaries"] = (

        grouped[
            "Beneficiary_CUSTOMER_NUMBER"
        ].nunique()

    )

    # MERCHANT DIVERSITY
    features["merchant_diversity"] = (

        grouped[
            "Merchant_ID_Masked"
        ].nunique()

    )

    # HIGH DIVERSITY FLAG
    q95 = (
        features[
            "unique_beneficiaries"
        ].quantile(0.95)
    )

    features["high_beneficiary_diversity"] = (

        features[
            "unique_beneficiaries"
        ] > q95

    ).astype("uint8")

    features = features.reset_index()

    print(
        "Network features done."
    )

    return features