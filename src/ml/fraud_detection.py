import pandas as pd

from sklearn.ensemble import (
    IsolationForest
)


def train_fraud_model(
    customer_ids,
    X_scaled
):

    print(
        "\nTraining fraud model...\n"
    )

    model = IsolationForest(

        n_estimators=200,

        contamination=0.02,

        random_state=42,

        n_jobs=-1
    )

    model.fit(X_scaled)

    anomaly_scores = (
        model.decision_function(
            X_scaled
        )
    )

    fraud_predictions = (
        model.predict(X_scaled)
    )

    results = pd.DataFrame({

        "CUSTOMER_NUMBER":
        customer_ids,

        "fraud_prediction":
        fraud_predictions,

        "anomaly_score":
        anomaly_scores
    })

    # -1 = anomaly
    results["is_high_risk"] = (

        results["fraud_prediction"]
        == -1

    ).astype(int)

    print(
        "Fraud model completed."
    )

    return model, results