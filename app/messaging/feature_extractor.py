import re
import math


def extract_features(message: str):

    words = message.split()

    total_words = len(words)

    total_chars = len(message)

    avg_word_length = (
        sum(len(word) for word in words) /
        max(total_words, 1)
    )

    uppercase_ratio = (
        sum(1 for c in message if c.isupper()) /
        max(total_chars, 1)
    )

    digit_ratio = (
        sum(1 for c in message if c.isdigit()) /
        max(total_chars, 1)
    )

    url_count = len(
        re.findall(r"(https?://\S+|www\.\S+)", message)
    )

    phone_count = len(
        re.findall(r"\+?\d{10,15}", message)
    )

    urgency_words = {
        "urgent",
        "now",
        "fast",
        "quick",
        "limited",
        "immediately",
    }

    cta_words = {
        "join",
        "click",
        "contact",
        "message",
        "dm",
        "add",
        "register",
    }

    financial_words = {
        "earn",
        "money",
        "income",
        "profit",
        "investment",
        "reward",
        "lottery",
    }

    urgency_score = sum(
        word in urgency_words
        for word in words
    )

    cta_score = sum(
        word in cta_words
        for word in words
    )

    financial_score = sum(
        word in financial_words
        for word in words
    )

    entropy = calculate_entropy(message)

    return {

        "total_words": total_words,

        "total_characters": total_chars,

        "avg_word_length": round(avg_word_length, 2),

        "uppercase_ratio": round(uppercase_ratio, 2),

        "digit_ratio": round(digit_ratio, 2),

        "url_count": url_count,

        "phone_count": phone_count,

        "urgency_score": urgency_score,

        "cta_score": cta_score,

        "financial_score": financial_score,

        "entropy": round(entropy, 2),
    }


def calculate_entropy(text: str):

    if not text:
        return 0

    probabilities = [
        text.count(char) / len(text)
        for char in set(text)
    ]

    return -sum(
        p * math.log2(p)
        for p in probabilities
    )