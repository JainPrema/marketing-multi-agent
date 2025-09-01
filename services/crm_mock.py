# services/crm_mock.py
# services/crm_mock.py
from fastapi import FastAPI, HTTPException
import pandas as pd
import os

app = FastAPI()

DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/leads.csv")

@app.get("/leads")
def get_leads():
    if not os.path.exists(DATA_PATH):
        raise HTTPException(status_code=500, detail="leads.csv not found")
    df = pd.read_csv(DATA_PATH)
    return df.to_dict(orient="records")

@app.get("/leads/{lead_id}")
def get_lead(lead_id: str):
    if not os.path.exists(DATA_PATH):
        raise HTTPException(status_code=500, detail="leads.csv not found")
    df = pd.read_csv(DATA_PATH)
    lead = df[df["lead_id"] == lead_id]
    if lead.empty:
        raise HTTPException(status_code=404, detail="Lead not found")
    return lead.iloc[0].to_dict()
