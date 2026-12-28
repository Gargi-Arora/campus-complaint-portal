import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline

data = pd.read_csv("data.csv")
model = make_pipeline(
    TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)),
    LogisticRegression(max_iter=1000),
)

folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
predicted = cross_val_predict(model, data["text"], data["category"], cv=folds)

print("Rows:", len(data))
print("Accuracy:", round(accuracy_score(data["category"], predicted), 2))
print(classification_report(data["category"], predicted, zero_division=0))