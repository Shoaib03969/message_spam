def make_decision(risk_score: int):

    if risk_score >= 80:
        return "blocked"

    if risk_score >= 40:
        return "review"

    return "allowed"