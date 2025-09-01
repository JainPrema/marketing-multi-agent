# services/esp_mock.py
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import csv, os

app = FastAPI()
OUT_CSV = "data/interactions_simulated.csv"

class SendRequest(BaseModel):
    lead_id: str
    campaign_id: str
    variant_id: str
    channel: str
    subject: str
    body: str

@app.post("/send")
def send(req: SendRequest):
    row = {
        "interaction_id": f"INTSIM{datetime.utcnow().strftime('%Y%m%d%H%M%S')}",
        "conversation_id": "",
        "lead_id": req.lead_id,
        "campaign_id": req.campaign_id,
        "timestamp": datetime.utcnow().isoformat(),
        "channel": req.channel,
        "event_type": "sent",
        "agent_id": "ENG-LOCAL",
        "variant_id": req.variant_id,
        "outcome": "none",
        "metadata_json": "{}"
    }
    write_header = not os.path.exists(OUT_CSV)
    with open(OUT_CSV, "a", newline='', encoding='utf-8') as f:
        if write_header:
            f.write(",".join(row.keys()) + "\n")
        f.write(",".join([str(v).replace(",", " ") for v in row.values()]) + "\n")
    return {"status":"sent","interaction_id": row["interaction_id"]}
