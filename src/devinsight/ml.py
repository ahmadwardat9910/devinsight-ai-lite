"""Category suggestion and duplicate detection. Both are advice only."""
from functools import lru_cache
from pathlib import Path

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

MODEL_PATH = Path(__file__).parents[2] / "models" / "category.joblib"
THRESHOLD = 0.2


@lru_cache(maxsize=1)
def load_model():
    # Only our own trained file is loaded: joblib files can run code
    return joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None


def suggest_category(text):
    model = load_model()
    return None if model is None else str(model.predict([text])[0])


def find_similar(text, issues, limit=3):
    """Return (issue, score) pairs for the most similar existing issues."""
    if not issues:
        return []
    texts = [f"{issue.title} {issue.description}" for issue in issues]
    vectorizer = TfidfVectorizer(stop_words="english", sublinear_tf=True)
    try:
        matrix = vectorizer.fit_transform(texts + [text])
    except ValueError:  # no usable words
        return []
    scores = linear_kernel(matrix[len(texts)], matrix[:len(texts)])[0]
    ranked = sorted(zip(issues, scores), key=lambda pair: pair[1], reverse=True)
    return [(issue, round(float(score), 2)) for issue, score in ranked[:limit] if score >= THRESHOLD]
