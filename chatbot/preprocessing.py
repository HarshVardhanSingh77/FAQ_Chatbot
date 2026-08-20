import re

STOP_WORDS = {
    "a", "an", "the",
    "is", "are", "am",
    "what", "when", "where", "who", "why", "how",
    "do", "does", "did",
    "can", "could", "would",
    "i", "me", "my", "you", "your",
    "to", "for", "of", "in", "on", "and", "or"
}

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z\s]", " ", text)

    tokens = text.split()

    cleaned_tokens = []

    for token in tokens:
        if token not in STOP_WORDS:
            cleaned_tokens.append(token)

    return " ".join(cleaned_tokens)

if __name__ == "__main__":
    question = "What are the admission requirements?"
    result = preprocess_text(question)

    print("Original:", question)
    print("Processed:", result)