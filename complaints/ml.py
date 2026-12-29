from pathlib import Path
import joblib
from functools import lru_cache
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    from sentence_transformers import SentenceTransformer, util
except ImportError:
    SentenceTransformer = None


@lru_cache(maxsize=1)
def get_embedder():
    return SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")


def find_duplicate(text, complaints):
    complaints = list(complaints)
    if not complaints:
        return None
    texts = [text] + [f"{c.title} {c.description}" for c in complaints]

    if SentenceTransformer:
        vectors = get_embedder().encode(texts)
        scores, cutoff = util.cos_sim(vectors[0], vectors[1:])[0], 0.65
    else:
        vectors = TfidfVectorizer(stop_words="english").fit_transform(texts)
        scores, cutoff = cosine_similarity(vectors[0], vectors[1:])[0], 0.5

    best = int(scores.argmax())
    return complaints[best] if float(scores[best]) >= cutoff else None