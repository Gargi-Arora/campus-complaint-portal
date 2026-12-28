import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

data = pd.read_csv("data.csv")
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    LogisticRegression(max_iter=1000),
)
model.fit(data["text"], data["category"])
joblib.dump(model, "complaints/category_model.joblib")
print("Model saved")