import pandas as pd
import numpy as np


def generate_recommendations(df):

    print(
        "\nGenerating recommendations...\n"
    )

    recommendations = pd.DataFrame()

    recommendations[
        "CUSTOMER_NUMBER"
    ] = df["CUSTOMER_NUMBER"]

    recommendation_list = []

    for _, row in df.iterrows():

        # =====================
        # CREDIT CARD
        # =====================

        if (

            row["credit_card_count"] == 0

            and

            row["AVG_CA_BALANCE_mean"]
            > 5000000

        ):

            recommendation = (
                "Premium Credit Card"
            )

        # =====================
        # PERSONAL LOAN
        # =====================

        elif (

            row["loan_account_count"] == 0

            and

            row["financial_health_score"]
            > 1

        ):

            recommendation = (
                "Personal Loan"
            )

        # =====================
        # SAVINGS
        # =====================

        elif (

            row["AVG_TD_BALANCE_mean"]
            < 1000000

        ):

            recommendation = (
                "Savings Account"
            )

        # =====================
        # INVESTMENT
        # =====================

        elif (

            row["AVG_CA_BALANCE_mean"]
            > 50000000

        ):

            recommendation = (
                "Investment Product"
            )

        else:

            recommendation = (
                "Digital Banking Bundle"
            )

        recommendation_list.append(
            recommendation
        )

    recommendations[
        "recommended_product"
    ] = recommendation_list

    print(
        "Recommendation engine completed."
    )

    return recommendations