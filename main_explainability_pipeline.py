import os

import pandas as pd

from src.ml.ml_preprocessing import *

from src.explainability.train_explainable_model import *

from src.explainability.feature_importance import *

from src.explainability.shap_explainer import *

from src.explainability.rule_explainer import *


# =====================================
# LOAD AI TABLE
# =====================================

print(
    "\nLoading AI table...\n"
)

df = pd.read_parquet(

    "data/feature_store/final_ai_bank_table.parquet"
)

print(df.shape)


# =====================================
# PREPARE ML DATA
# =====================================

ml_data = prepare_ml_dataset(df)

X_scaled = ml_data[
    "X_scaled"
]

# =====================================
# REMOVE LEAKAGE COLUMNS
# =====================================

LEAKAGE_COLUMNS = [

    "fraud_prediction",
    "is_high_risk",
    "anomaly_score",
    "persona_cluster",
    "recommended_product",
    "pca_1",
    "pca_2"
]

X_scaled = X_scaled.drop(

    columns=LEAKAGE_COLUMNS,

    errors="ignore"
)

feature_names = (
    X_scaled.columns
)

fraud_labels = df[
    "is_high_risk"
]


# =====================================
# TRAIN EXPLAINABLE MODEL
# =====================================

model = train_explainable_model(

    X_scaled,
    fraud_labels
)


# =====================================
# FEATURE IMPORTANCE
# =====================================

importance_df = (
    get_feature_importance(

        model,
        feature_names
    )
)

print(
    "\nTop Risk Features:\n"
)

print(
    importance_df.head(15)
)


# =====================================
# SHAP
# =====================================

shap_results = (
    generate_shap_explanations(

        model,
        X_scaled
    )
)


# =====================================
# RULE EXPLANATIONS
# =====================================

print(
    "\nGenerating rule explanations...\n"
)

df["risk_explanations"] = df.apply(

    explain_customer_risk,

    axis=1
)


# =====================================
# CREATE OUTPUT DIRECTORY
# =====================================

os.makedirs(

    "data/output",

    exist_ok=True
)


# =====================================
# SAVE FEATURE IMPORTANCE
# =====================================

importance_df.to_csv(

    "data/output/feature_importance.csv",

    index=False
)


# =====================================
# SAVE EXPLAINABLE TABLE
# =====================================

df.to_parquet(

    "data/output/explainable_ai_table.parquet",

    engine="pyarrow",

    compression="snappy",

    index=False
)


# =====================================
# SUMMARY
# =====================================

print(
    "\nExplainability pipeline completed.\n"
)

print(
    "\nTop 10 Important Features:\n"
)

print(
    importance_df.head(10)
)

print(
    "\nSample Risk Explanations:\n"
)

print(

    df[
        [

            "CUSTOMER_NUMBER",

            "risk_score",

            "risk_explanations"

        ]
    ].head()
)