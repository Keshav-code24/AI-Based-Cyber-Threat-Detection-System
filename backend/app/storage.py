from pathlib import Path
from datetime import datetime, timezone
import json, os
FILE = Path(__file__).resolve().parents[1] / "data" / "detections.jsonl"
def save(record):
    record = {**record, "created_at":datetime.now(timezone.utc).isoformat()}
    uri = os.getenv("MONGO_URI","").strip()
    if uri:
        try:
            from pymongo import MongoClient
            c = MongoClient(uri, serverSelectionTimeoutMS=1200)
            c[os.getenv("MONGO_DB","cyber_threat_detection")]["detections"].insert_one(record.copy())
            return
        except Exception: pass
    FILE.parent.mkdir(parents=True,exist_ok=True)
    with FILE.open("a",encoding="utf-8") as f: f.write(json.dumps(record)+"\n")
def history(limit=100):
    uri = os.getenv("MONGO_URI","").strip()
    if uri:
        try:
            from pymongo import MongoClient
            c = MongoClient(uri,serverSelectionTimeoutMS=1200)
            docs=list(c[os.getenv("MONGO_DB","cyber_threat_detection")]["detections"].find({},{"_id":0}).sort("created_at",-1).limit(limit))
            if docs: return docs
        except Exception: pass
    if not FILE.exists(): return []
    rows=[]
    for line in FILE.read_text(encoding="utf-8").splitlines():
        try: rows.append(json.loads(line))
        except Exception: pass
    return list(reversed(rows[-limit:]))
