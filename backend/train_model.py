import json, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer

# 1. Load your hand-labeled logs
with open("../data/labeled_logs.json") as f:
    data = json.load(f)

texts = [r["record_text"] for r in data]
labels = [r["threat_level"] for r in data]

# 2. Vectorize ALL fields as text
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)

# 3. Train
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X, labels)

# 4. Persist
joblib.dump(clf, "../models/threat_model.pkl")
joblib.dump(vectorizer, "../models/vectorizer.pkl")
print("✔ Model and vectorizer saved.")
