from pathlib import Path
import joblib
from functools import lru_cache
from sentence_transformers import SentenceTransformer, util


model = joblib.load(Path(__file__).parent / "category_model.joblib")


def predict_category(text):
    return str(model.predict([text])[0])
HIGH_WORDS = ["fire", "shock", "exposed wire", "injury", "stranger", "theft",
              "harass", "snake", "gas leak", "dogs"]
MEDIUM_WORDS = ["not working", "broken", "leak", "stale", "insect", "no water"]


def predict_urgency(text):
    text = text.lower()
    if any(word in text for word in HIGH_WORDS):
        return "high"
    if any(word in text for word in MEDIUM_WORDS):
        return "medium"
    return "low"
@lru_cache(maxsize=1)
def get_embedder():
    return SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")


def find_duplicate(text, complaints):
    complaints = list(complaints)
    if not complaints:
        return None
    texts = [text] + [f"{c.title} {c.description}" for c in complaints]
    vectors = get_embedder().encode(texts)
    scores = util.cos_sim(vectors[0], vectors[1:])[0]
    best = int(scores.argmax())
    return complaints[best] if float(scores[best]) >= 0.65 else None