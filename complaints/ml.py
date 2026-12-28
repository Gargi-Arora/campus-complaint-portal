from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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
def find_duplicate(text, complaints):
    complaints = list(complaints)
    if not complaints:
        return None
    texts = [text] + [f"{c.title} {c.description}" for c in complaints]
    vectors = TfidfVectorizer(stop_words="english").fit_transform(texts)
    scores = cosine_similarity(vectors[0], vectors[1:])[0]
    best = scores.argmax()
    return complaints[best] if scores[best] >= 0.5 else None