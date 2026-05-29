import pandas as pd


def build_device_features(df):

    print(
        "Building device intelligence..."
    )

    grouped = df.groupby(
        "CUSTOMER_NUMBER"
    )

    features = pd.DataFrame()

    # UNIQUE DEVICES
    features["unique_devices"] = (

        grouped["Device_ID_Hash"]
        .nunique()

    )

    # UNIQUE OS
    features["unique_os"] = (

        grouped["Device_OS"]
        .nunique()

    )

    # PROXY USAGE
    proxy_ratio = (

        grouped["IP_Address_Proxy"]
        .apply(
            lambda x:
            (x == "Proxy").mean()
        )

    )

    features["proxy_usage_ratio"] = (
        proxy_ratio
    )

    # DEVICE RISK SCORE
    features["device_risk_score"] = (

        features["unique_devices"] * 0.4
        +
        features["proxy_usage_ratio"] * 0.6

    )

    features = features.reset_index()

    print(
        "Device intelligence done."
    )

    return features