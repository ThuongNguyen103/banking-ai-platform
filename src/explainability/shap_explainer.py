import shap
import pandas as pd


def generate_shap_explanations(

    model,
    X_scaled,
    sample_size=1000
):

    print(
        "\nGenerating SHAP explanations...\n"
    )

    sample_data = X_scaled.sample(

        min(sample_size, len(X_scaled)),

        random_state=42
    )

    explainer = shap.TreeExplainer(
        model
    )

    shap_values = explainer.shap_values(
        sample_data
    )

    print(
        "SHAP completed."
    )

    return {

        "explainer":
        explainer,

        "sample_data":
        sample_data,

        "shap_values":
        shap_values
    }