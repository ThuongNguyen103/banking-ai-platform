from src.data.load_data import *
from src.data.cleaning import *

from src.features.customer_features import *
from src.features.transaction_features import *
from src.features.activity_features import *
from src.features.deposit_features import *
from src.features.lending_features import *
from src.features.card_features import *

from src.features.preprocessing import *

from src.features.build_feature_store import *

# ADVANCED
from src.features.advanced.advanced_cleaning import *
from src.features.advanced.behavior_features import *
from src.features.advanced.device_features import *
from src.features.advanced.network_features import *
from src.features.advanced.financial_features import *
from src.features.advanced.risk_features import *


# =====================================
# LOAD DATA
# =====================================

print("\nLoading datasets...\n")

datasets = load_datasets()


# =====================================
# CLEAN DATA
# =====================================

print("\nCleaning datasets...\n")

datasets["customer"] = clean_customer(
    datasets["customer"]
)

datasets["transaction"] = clean_transaction(
    datasets["transaction"]
)

datasets["activity"] = clean_activity(
    datasets["activity"]
)

datasets["deposit"] = clean_deposit(
    datasets["deposit"]
)

datasets["lending"] = clean_lending(
    datasets["lending"]
)

datasets["card"] = clean_card(
    datasets["card"]
)


# =====================================
# ADVANCED CLEANING
# =====================================

print("\nAdvanced transaction cleaning...\n")

datasets["transaction"] = (
    clean_transaction_advanced(
        datasets["transaction"]
    )
)


# =====================================
# BASIC FEATURES
# =====================================

print("\nBuilding basic features...\n")

customer_features = (
    build_customer_features(
        datasets["customer"]
    )
)

transaction_features = (
    build_transaction_features(
        datasets["transaction"]
    )
)

activity_features = (
    build_activity_features(
        datasets["activity"]
    )
)

deposit_features = (
    build_deposit_features(
        datasets["deposit"]
    )
)

lending_features = (
    build_lending_features(
        datasets["lending"]
    )
)

card_features = (
    build_card_features(
        datasets["card"]
    )
)


# =====================================
# ADVANCED FEATURES
# =====================================

print("\nBuilding advanced features...\n")

behavior_features = (
    build_behavior_features(
        datasets["transaction"]
    )
)

device_features = (
    build_device_features(
        datasets["transaction"]
    )
)

network_features = (
    build_network_features(
        datasets["transaction"]
    )
)

financial_features = (
    build_financial_features(

        datasets["deposit"],
        datasets["lending"],
        datasets["card"]

    )
)


# =====================================
# MERGE ALL FEATURES
# =====================================

print("\nMerging feature tables...\n")

final_features = merge_features([

    customer_features,
    transaction_features,
    activity_features,
    deposit_features,
    lending_features,
    card_features,

    behavior_features,
    device_features,
    network_features,
    financial_features
])


# =====================================
# PREPROCESS FEATURES
# =====================================

print("\nPreprocessing features...\n")

final_features = preprocess_features(
    final_features
)


# =====================================
# BUILD RISK FEATURES
# =====================================

print("\nBuilding risk intelligence...\n")

risk_features = build_risk_features(
    final_features
)

final_features = merge_features([
    final_features,
    risk_features
])


# =====================================
# FINAL PREPROCESS
# =====================================

final_features = preprocess_features(
    final_features
)


# =====================================
# SAVE FINAL TABLE
# =====================================

print("\nSaving feature store...\n")

final_features.to_parquet(

    "data/feature_store/customer_intelligence_table.parquet",

    engine="pyarrow",
    compression="snappy",
    index=False
)


# =====================================
# SUMMARY
# =====================================

print("\nPipeline completed.\n")

print("Final Shape:")
print(final_features.shape)

print("\nColumns:")
print(final_features.columns.tolist())

print("\nMissing Values:")
print(final_features.isnull().sum().sum())

print("\nSample:")
print(final_features.head())