import re
from collections import Counter


_FAKE_NEWS_CUES = {
    "shocking",
    "you won't believe",
    "miracle",
    "secret",
    "they don't want you to know",
    "breaking",
    "viral",
    "click here",
    "guaranteed",
}

_SARCASTIC_CUES = {
    "yeah right",
    "sure",
    "totally",
    "as if",
    "right...",
    "thanks a lot",
    "great job",
}

_POSITIVE_WORDS = {
    "amazing",
    "awesome",
    "beautiful",
    "brilliant",
    "excellent",
    "fantastic",
    "fun",
    "good",
    "great",
    "love",
    "loved",
    "outstanding",
    "perfect",
    "solid",
    "strong",
    "superb",
    "wonderful",
}

_NEGATIVE_WORDS = {
    "awful",
    "bad",
    "boring",
    "confusing",
    "dull",
    "forgettable",
    "hate",
    "hated",
    "poor",
    "terrible",
    "weak",
    "worse",
    "worst",
}

_STOPWORDS = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "but",
    "by",
    "for",
    "if",
    "in",
    "is",
    "it",
    "of",
    "on",
    "or",
    "that",
    "the",
    "to",
    "was",
    "with",
    "you",
    "your",
}


def _tokenize(text):
    return re.findall(r"[a-zA-Z']+", text.lower())


def _sentence_split(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def _keyword_score(text, cues):
    text_lc = text.lower()
    score = 0
    matched = []
    for cue in cues:
        if cue in text_lc:
            score += 1
            matched.append(cue)
    return score, matched


def detect_fake_news(text):
    score, matched = _keyword_score(text, _FAKE_NEWS_CUES)
    exclamations = text.count("!")
    upper_ratio = _uppercase_ratio(text)
    total_score = score + (1 if exclamations >= 3 else 0) + (1 if upper_ratio > 0.3 else 0)
    label = "likely_fake" if total_score >= 2 else "likely_real"
    return {
        "task": "fake_news",
        "label": label,
        "score": total_score,
        "signals": {
            "matched_cues": matched,
            "exclamation_count": exclamations,
            "uppercase_ratio": round(upper_ratio, 2),
        },
    }


def movie_sentiment(text):
    tokens = _tokenize(text)
    counts = Counter(tokens)
    pos = sum(counts[w] for w in _POSITIVE_WORDS)
    neg = sum(counts[w] for w in _NEGATIVE_WORDS)
    total = pos + neg
    if total == 0:
        label = "neutral"
        score = 0.0
    else:
        score = (pos - neg) / total
        label = "positive" if score > 0.1 else "negative" if score < -0.1 else "neutral"
    return {
        "task": "movie_sentiment",
        "label": label,
        "score": round(score, 2),
        "signals": {"positive_hits": pos, "negative_hits": neg},
    }


def detect_sarcasm(text):
    score, matched = _keyword_score(text, _SARCASTIC_CUES)
    has_ellipsis = "..." in text
    has_exclaim = "!" in text and "!" in text.replace("!!", "")
    total_score = score + (1 if has_ellipsis else 0) + (1 if has_exclaim else 0)
    label = "likely_sarcasm" if total_score >= 2 else "likely_literal"
    return {
        "task": "sarcasm",
        "label": label,
        "score": total_score,
        "signals": {
            "matched_cues": matched,
            "ellipsis": has_ellipsis,
            "exclaim": has_exclaim,
        },
    }


def summarize_text(text, max_sentences=2):
    sentences = _sentence_split(text)
    if not sentences:
        return {"task": "summarize", "summary": "", "signals": {"sentences": 0}}
    if len(sentences) <= max_sentences:
        return {
            "task": "summarize",
            "summary": " ".join(sentences),
            "signals": {"sentences": len(sentences)},
        }

    words = [w for w in _tokenize(text) if w not in _STOPWORDS]
    frequencies = Counter(words)
    if not frequencies:
        return {
            "task": "summarize",
            "summary": " ".join(sentences[:max_sentences]),
            "signals": {"sentences": len(sentences)},
        }

    sentence_scores = []
    for idx, sentence in enumerate(sentences):
        tokens = [w for w in _tokenize(sentence) if w not in _STOPWORDS]
        score = sum(frequencies[t] for t in tokens)
        sentence_scores.append((score, idx, sentence))

    sentence_scores.sort(reverse=True)
    top = sorted(sentence_scores[:max_sentences], key=lambda x: x[1])
    summary = " ".join(item[2] for item in top)
    return {
        "task": "summarize",
        "summary": summary,
        "signals": {"sentences": len(sentences), "picked": [i[1] for i in top]},
    }


def _uppercase_ratio(text):
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return 0.0
    upper = sum(1 for c in letters if c.isupper())
    return upper / len(letters)
