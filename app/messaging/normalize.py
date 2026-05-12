import re


def normalize_message(text: str):

    text = text.lower().strip()

    text = re.sub(r"\s+", " ", text)

    text = re.sub(
        r"[^a-zA-Z0-9\s:/._-]",
        "",
        text
    )

    return text