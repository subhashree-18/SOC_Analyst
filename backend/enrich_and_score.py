import joblib
from pymongo import MongoClient
from dotenv import load_dotenv
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import os

load_dotenv()

client = MongoClient("mongodb://localhost:27017/")
col = client["soc_assistant_db"]["logs"]

MODEL_PATH = "../models/threat_model.pkl"
VEC_PATH = "../models/vectorizer.pkl"

# Check if model exists
if not os.path.exists(MODEL_PATH) or not os.path.exists(VEC_PATH):
    print("[INFO] No saved model found — training from MongoDB logs with labels")
    df = pd.DataFrame(list(col.find({"threat_level": {"$ne": "unknown"}})))

    if df.empty:
        raise ValueError("No labeled logs found in MongoDB to train model.")

    # Remove rows where record_text is missing or NaN
    df = df.dropna(subset=["record_text"])
    df["record_text"] = df["record_text"].astype(str)

    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(df["record_text"])
    y = df["threat_level"]

    clf = MultinomialNB()
    clf.fit(X, y)

    os.makedirs("../models", exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    joblib.dump(vectorizer, VEC_PATH)
    print("[INFO] Model trained and saved.")
else:
    print("[INFO] Loading existing model and vectorizer.")
    clf = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VEC_PATH)

# Enrich unknown threat levels
for doc in col.find({"threat_level": "unknown"}):
    text = str(doc.get("record_text", "") or "")
    X = vectorizer.transform([text])
    pred = clf.predict(X)[0]
    col.update_one({"_id": doc["_id"]}, {"$set": {"threat_level": pred}})
