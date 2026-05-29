import pandas as pd

from xgboost import XGBClassifier


def train_explainable_model(

    X_scaled,
    fraud_labels
):

    print(
        "\nTraining explainable model...\n"
    )

    model = XGBClassifier(

        n_estimators=200,

        max_depth=6,

        learning_rate=0.05,

        subsample=0.8,

        colsample_bytree=0.8,

        random_state=42
    )

    model.fit(

        X_scaled,
        fraud_labels
    )

    print(
        "Explainable model completed."
    )

    return model