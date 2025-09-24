# backend/generate_labels.py

import json
from parse_logs import parse_log_csv  # this now auto-flattens into record_text

# 1. Parse fresh logs (includes record_text)
logs = parse_log_csv("../data/sample_log.csv")

# 2. Apply your labeling heuristic
for entry in logs:
    entry["threat_level"] = "High" if entry["action"] == "BLOCKED" else "Low"

# 3. Save it back
with open("../data/labeled_logs.json", "w") as f:
    json.dump(logs, f, indent=4)

print("Rebuilt labeled_logs.json with record_text!")
