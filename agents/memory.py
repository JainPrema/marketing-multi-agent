# agents/memory.py
import sqlite3, json, os
from datetime import datetime, timezone
DB = "data/memory.db"
def init():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS memory_short_term (id TEXT PRIMARY KEY, lead_id TEXT, ts TEXT, kind TEXT, payload_json TEXT)")
    cur.execute("CREATE TABLE IF NOT EXISTS memory_long_term (id TEXT PRIMARY KEY, lead_id TEXT, created_ts TEXT, fact_json TEXT)")
    conn.commit()
    conn.close()

def save_short(id, lead_id, kind, payload):
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("INSERT OR REPLACE INTO memory_short_term VALUES (?,?,?,?,?)", (id, lead_id, datetime.now(timezone.utc).isoformat(), kind, json.dumps(payload)))
    conn.close()

if __name__ == "__main__":
    init()
    save_short("m1","L0000001","conversation", {"last_message":"interested in audit"})
    print("Saved memory")
