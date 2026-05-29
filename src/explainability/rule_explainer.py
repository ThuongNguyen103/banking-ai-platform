def explain_customer_risk(row):

    explanations = []

    # =========================
    # DEVICE RISK
    # =========================

    if row["unique_devices"] >= 3:

        explanations.append(
            "Multiple devices detected"
        )

    # =========================
    # PROXY USAGE
    # =========================

    if row["proxy_usage_ratio"] > 0.1:

        explanations.append(
            "Proxy/VPN usage detected"
        )

    # =========================
    # NIGHT ACTIVITY
    # =========================

    if row[
        "night_transaction_ratio"
    ] > 0.2:

        explanations.append(
            "High night transaction activity"
        )

    # =========================
    # HIGH VOLATILITY
    # =========================

    if row[
        "transaction_amount_cv"
    ] > 1:

        explanations.append(
            "Highly volatile transaction behavior"
        )

    # =========================
    # BENEFICIARY DIVERSITY
    # =========================

    if row[
        "high_beneficiary_diversity"
    ] == 1:

        explanations.append(
            "Large beneficiary network detected"
        )

    # =========================
    # CREDIT UTILIZATION
    # =========================

    if row[
        "credit_utilization_ratio"
    ] > 0.5:

        explanations.append(
            "High credit utilization"
        )

    # =========================
    # RISK SCORE
    # =========================

    if row[
        "risk_score"
    ] > 0.3:

        explanations.append(
            "Elevated behavioral risk score"
        )

    # =========================
    # FALLBACK
    # =========================

    if len(explanations) == 0:

        explanations.append(
            "Normal banking behavior"
        )

    return explanations