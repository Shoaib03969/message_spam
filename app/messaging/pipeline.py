from app.messaging.normalize import normalize_message

from app.messaging.feature_extractor import (
    extract_features
)

from app.messaging.embeddings import (
    generate_embedding
)

from app.messaging.behavior import (
    analyze_behavior
)

from app.messaging.risk_engine import (
    calculate_risk
)

from app.messaging.decision import (
    make_decision
)


def run_message_pipeline(
    sender_id: str,
    receiver_id: str,
    message: str
):

    # NORMALIZE MESSAGE
    normalized_message = normalize_message(
        message
    )

    # EXTRACT FEATURES
    features = extract_features(
        normalized_message
    )

    # ANALYZE USER BEHAVIOR
    behavior = analyze_behavior(
        sender_id
    )

    # MERGE BEHAVIOR FEATURES
    features.update(behavior)

    # GENERATE SEMANTIC EMBEDDING
    embedding = generate_embedding(
        normalized_message
    )

    # ADD EMBEDDING SIGNALS
    # embedding magnitude can indicate semantic complexity
    embedding_strength = round(
        sum(abs(x) for x in embedding[:20]) / 20,
        2
    )

    features["embedding_strength"] = embedding_strength

    # CALCULATE RISK SCORE
    risk_score = calculate_risk(
        features
    )

    # FINAL DECISION
    decision = make_decision(
        risk_score
    )

    return {

        "sender_id": sender_id,

        "receiver_id": receiver_id,

        "original_message": message,

        "normalized_message": normalized_message,

        "features": features,

        "risk_score": risk_score,

        "decision": decision
    }