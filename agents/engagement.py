# agents/engagement.py
from fastapi import FastAPI
import requests, os
from jinja2 import Template
import uvicorn
from pydantic import BaseModel

app = FastAPI()
CRM_URL = "http://localhost:8200"
ESP_URL = "http://localhost:8025"

# simple template store (in real project use Jinja files)
TEMPLATES = {
    "VAR00001": "Hello {{first_name}}, quick win: optimize your funnel. Book demo: {{cta}}",
    "VAR00002": "Hey {{first_name}}, learn how to optimize your funnel. {{cta}}",
    "default": "Hi {{first_name}}, we can help with integrations. {{cta}}"
}

class SendReq(BaseModel):
    lead_id: str
    campaign_id: str

@app.post("/send_campaign")
def send_campaign(req: SendReq):
    # 1. get lead from CRM
    lead = requests.get(f"{CRM_URL}/leads/{req.lead_id}").json()
    # 2. ask optimizer for variant
    vresp = requests.get(f"http://localhost:8103/choose_variant/{req.campaign_id}").json()
    variant = vresp.get("variant") or "default"
    # 3. render template
    tpl = TEMPLATES.get(variant, TEMPLATES["default"])
    t = Template(tpl)
    body = t.render(first_name=lead.get("first_name","there"), cta="Book Demo")
    # 4. send to ESP
    send_payload = {"lead_id": req.lead_id, "campaign_id": req.campaign_id, "variant_id": variant, "channel": "Email", "subject": "Quick win", "body": body}
    r = requests.post(f"{ESP_URL}/send", json=send_payload)
    return {"status":"sent", "esp_resp": r.json(), "rendered": body}
