"""Small extractive retriever used to answer questions with authorized meeting evidence."""

import re
import unicodedata

TOKEN = re.compile(r"[\wÀ-ÖØ-öø-ÿ]+", re.UNICODE)
STOP = {
    "a",
    "au",
    "aux",
    "avec",
    "dans",
    "de",
    "des",
    "du",
    "en",
    "et",
    "for",
    "from",
    "in",
    "is",
    "la",
    "le",
    "les",
    "of",
    "on",
    "the",
    "to",
    "un",
    "une",
    "what",
    "who",
    "when",
    "where",
    "which",
    "with",
    "and",
    "que",
    "qui",
    "quoi",
    "comment",
}


def tokens(text: str) -> set[str]:
    normalized = unicodedata.normalize("NFKD", text.casefold())
    words = {word for word in TOKEN.findall(normalized) if len(word) > 2 and word not in STOP}
    return words


def retrieve(query: str, documents: list[dict], limit: int = 5) -> list[dict]:
    """Return highest lexical-overlap passages; authorization must be applied upstream."""
    query_terms = tokens(query)
    if not query_terms:
        return []
    ranked = []
    for document in documents:
        content = document["text"].strip()
        terms = tokens(content)
        overlap = query_terms & terms
        if not overlap:
            continue
        phrase_bonus = 0.5 if query.casefold() in content.casefold() else 0.0
        score = len(overlap) / len(query_terms) + phrase_bonus
        ranked.append({**document, "score": round(score, 4)})
    return sorted(ranked, key=lambda item: (-item["score"], item["meeting_id"], item["text"]))[
        :limit
    ]
