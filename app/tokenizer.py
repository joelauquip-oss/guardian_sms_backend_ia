import re

def tokenize_sms(text: str) -> str:
    cleaned = text

    cleaned = re.sub(r"\b[\w\.-]+@[\w\.-]+\.\w+\b", "<EMAIL>", cleaned)
    cleaned = re.sub(r"\b(?:\+51\s?)?9\d{8}\b", "<PHONE>", cleaned)
    cleaned = re.sub(r"\b\d{8}\b", "<DNI>", cleaned)
    cleaned = re.sub(r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b", "<CARD>", cleaned)
    cleaned = re.sub(r"\b\d{6,20}\b", "<ACCOUNT>", cleaned)
    cleaned = re.sub(r"\b\d{4,6}\b", "<CODE>", cleaned)
    cleaned = re.sub(
        r"(https?://)?(www\.)?([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(/[^\s]*)?",
        r"<URL_DOMAIN:\3>",
        cleaned,
    )
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned
