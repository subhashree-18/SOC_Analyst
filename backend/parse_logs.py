import csv, json

def flatten_record(record: dict) -> str:
    """
    Turn any dict into a single "key=val; key2=val2; …" string,
    sorting keys so order is deterministic.
    """
    parts = []
    for k in sorted(record.keys()):
        parts.append(f"{k}={record[k]}")
    return "; ".join(parts)

def parse_log_csv(path):
    parsed = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            # cast numbers when possible
            rec = {}
            for k,v in row.items():
                if v.isdigit():
                    rec[k] = int(v)
                else:
                    try: rec[k] = float(v)
                    except: rec[k] = v
            rec["record_text"] = flatten_record(rec)
            rec["threat_level"] = "unknown"
            parsed.append(rec)
    return parsed

def parse_log_json(path):
    data = json.load(open(path))
    parsed = []
    for entry in data:
        rec = dict(entry)  # copy everything
        rec["record_text"] = flatten_record(rec)
        rec["threat_level"] = entry.get("threat_level","unknown")
        parsed.append(rec)
    return parsed
