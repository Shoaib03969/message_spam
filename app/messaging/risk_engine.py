def calculate_risk(features: dict):

    risk_score = 0

    # URGENCY SIGNALS
    risk_score += features.get(
        "urgency_score",
        0
    ) * 10

    # FINANCIAL LANGUAGE
    risk_score += features.get(
        "financial_score",
        0
    ) * 15

    # CTA / MANIPULATIVE ACTIONS
    risk_score += features.get(
        "cta_score",
        0
    ) * 10

    # URLS
    risk_score += features.get(
        "url_count",
        0
    ) * 20

    # PHONE NUMBERS
    risk_score += features.get(
        "phone_count",
        0
    ) * 15

    # MESSAGE SPAMMING BEHAVIOR
    if features.get(
        "message_count",
        0
    ) > 10:

        risk_score += 20

    # HIGH ENTROPY / RANDOMNESS
    if features.get(
        "entropy",
        0
    ) > 4:

        risk_score += 15

    # EXCESSIVE CAPITALIZATION
    if features.get(
        "uppercase_ratio",
        0
    ) > 0.3:

        risk_score += 10

    # EMBEDDING SIGNAL
    if features.get(
        "embedding_strength",
        0
    ) > 0.6:

        risk_score += 15

    # LIMIT SCORE
    risk_score = min(
        int(risk_score),
        100
    )

    return risk_score