from collections import defaultdict


USER_ACTIVITY = defaultdict(int)


def analyze_behavior(sender_id: str):

    USER_ACTIVITY[sender_id] += 1

    return {

        "message_count": USER_ACTIVITY[sender_id]
    }