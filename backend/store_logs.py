import json
from pymongo import MongoClient
from parse_logs import parse_log_csv

# 1. Parse the CSV (reuse your parser)
input_csv = "../data/sample_log.csv"
logs = parse_log_csv(input_csv)

# 2. Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["soc_assistant_db"]      # database name
collection = db["logs"]              # collection name

# 3. Insert logs (bulk)
if logs:
    result = collection.insert_many(logs)
    print(f"Inserted {len(result.inserted_ids)} log entries into MongoDB.")
else:
    print("No logs to insert.")

# 4. Optional: Verify insertion by counting
count = collection.count_documents({})
print(f"Total documents in collection: {count}")
