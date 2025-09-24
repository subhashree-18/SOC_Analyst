from flask import Flask, request, jsonify
from pymongo import MongoClient
from parse_logs import parse_log_csv, parse_log_json
from enrich_and_score import clf, vectorizer, col
from flask_cors import CORS
app = Flask(__name__)
CORS(app) 

app = Flask(__name__)

@app.route("/classify-logs", methods=["POST"])
def classify_logs():
    # 1. Save uploaded file temporarily
    f = request.files["logfile"]
    ext = f.filename.rsplit(".", 1)[-1].lower()
    tmp_path = f"../data/uploaded.{ext}"
    f.save(tmp_path)

    # 2. Parse logs
    if ext == "csv":
        records = parse_log_csv(tmp_path)
    elif ext == "json":
        records = parse_log_json(tmp_path)
    else:
        # Fallback: raw lines
        records = [{"record_text": line.strip(), "threat_level": "unknown"}
                   for line in open(tmp_path)]

    # 3. Insert parsed records into MongoDB
    res = col.insert_many(records)
    doc_ids = res.inserted_ids

    # 4. Enrich & classify these records
    for doc in col.find({"_id": {"$in": doc_ids}}):
        text = doc["record_text"]
        X_doc = vectorizer.transform([text])
        pred = clf.predict(X_doc)[0]
        col.update_one({"_id": doc["_id"]}, {"$set": {"threat_level": pred}})

    # 5. Build response summary
    levels = ["Critical", "High", "Medium", "Low"]
    counts = {lvl: col.count_documents({"_id": {"$in": doc_ids}, "threat_level": lvl})
              for lvl in levels}

    # 6. Return a few sample classified logs
    samples = list(col.find({"_id": {"$in": doc_ids}}).limit(10))
    for s in samples:
        s["_id"] = str(s["_id"])

    return jsonify({"counts": counts, "samples": samples})


if __name__ == "__main__":
    app.run(debug=True)
