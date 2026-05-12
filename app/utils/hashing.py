import hashlib

def generate_message_hash(message: str):

    return hashlib.sha256(
        message.encode()
    ).hexdigest()