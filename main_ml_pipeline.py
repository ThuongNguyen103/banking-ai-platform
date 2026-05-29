import pandas as pd

from src.ml.ml_preprocessing import *

from src.ml.fraud_detection import *

from src.ml.persona_clustering import *

from src.ml.recommendation_engine import *


# =====================================
# LOAD FEATURE STORE
# =====================================

print(
    "\nLoading feature store...\n"
)

df = pd.read_parquet(

    "data/feature_store/customer_intelligence_table.parquet"
)

print(df.shape)


# =====================================
# PREPARE ML DATA
# =====================================

ml_data = prepare_ml_dataset(df)

customer_ids = ml_data[
    "customer_ids"
]

X_scaled = ml_data[
    "X_scaled"
]


# =====================================
# FRAUD MODEL
# =====================================

fraud_model, fraud_results = (
    train_fraud_model(

        customer_ids,
        X_scaled
    )
)


# =====================================
# PERSONA CLUSTERING
# =====================================

cluster_model, cluster_results = (
    train_persona_clustering(

        customer_ids,
        X_scaled
    )
)


# =====================================
# RECOMMENDATION ENGINE
# =====================================

recommendation_results = (
    generate_recommendations(df)
)


# =====================================
# MERGE ML RESULTS
# =====================================

final_ml_results = df.merge(

    fraud_results,

    on="CUSTOMER_NUMBER",

    how="left"
)

final_ml_results = final_ml_results.merge(

    cluster_results,

    on="CUSTOMER_NUMBER",

    how="left"
)

final_ml_results = final_ml_results.merge(

    recommendation_results,

    on="CUSTOMER_NUMBER",

    how="left"
)


# =====================================
# SAVE RESULTS
# =====================================

final_ml_results.to_parquet(

    "data/feature_store/final_ai_bank_table.parquet",

    engine="pyarrow",

    compression="snappy",

    index=False
)


# =====================================
# SUMMARY
# =====================================

print("\nML Pipeline Completed.\n")

print(final_ml_results.shape)

print(
    final_ml_results[
        [

            "CUSTOMER_NUMBER",

            "is_high_risk",

            "persona_cluster",

            "recommended_product"

        ]
    ].head()
)