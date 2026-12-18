import re

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "of", "on", "or", "the", "to", "with",
}


def split_claims(answer):
    return [text.strip() for text in re.split(r"[.!?]+", answer) if text.strip()]


def get_words(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return set(word for word in words if word not in STOP_WORDS)


def check_answer(reference, answer):
    reference_words = get_words(reference)
    results = []

    for claim in split_claims(answer):
        claim_words = get_words(claim)
        matching_words = claim_words & reference_words

        if claim_words and matching_words == claim_words:
            verdict = "SUPPORTED"
        elif matching_words:
            verdict = "PARTIAL"
        else:
            verdict = "UNSUPPORTED"

        results.append({"claim": claim, "verdict": verdict})

    return results
