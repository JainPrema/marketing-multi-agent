# agents/lead_triage.py
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import joblib, os
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

DATA_DIR = "../data"
MODEL_DIR = "./models"
os.makedirs(MODEL_DIR, exist_ok=True)

# Quick trainer (run as script)
def train():
    leads = pd.read_csv(f"{DATA_DIR}/leads.csv")
    conv = pd.read_csv(f"{DATA_DIR}/conversations.csv")
    # join by lead_id: we need text - dataset may not have it; use triage_category as label
    # Use triage_category field as labels: 'General Inquiry', 'Cold Lead', etc.
    df = leads.copy()
    df['text'] = df['lead_status'].fillna('') + " " + df['source'].fillna('')
    # create simple mapping to 3 labels
    def map_label(x):
        if "Cold" in str(x): return "Cold Lead"
        if "Inquiry" in str(x): return "General Inquiry"
        return "Campaign Qualified"
    df['label'] = df['triage_category'].apply(map_label)
    X = df['text'].fillna('')
    y = df['label']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipe = make_pipeline(TfidfVectorizer(max_features=2000), LogisticRegression(max_iter=1000))
    pipe.fit(X_train, y_train)
    print("test score", pipe.score(X_test, y_test))
    joblib.dump(pipe, os.path.join(MODEL_DIR, "triage_model.joblib"))

# FastAPI serving
app = FastAPI()
from pydantic import BaseModel
class PredictReq(BaseModel):
    lead_id: str
    text: str = ""

model = None
def load_model():
    global model
    model = joblib.load(os.path.join(MODEL_DIR, "triage_model.joblib"))

@app.on_event("startup")
def startup_event():
    if not os.path.exists(os.path.join(MODEL_DIR, "triage_model.joblib")):
        print("Training model...")
        train()
    load_model()

@app.post("/classify")
def classify(req: PredictReq):
    text = req.text or ""
    pred = model.predict([text])[0]
    probs = model.predict_proba([text])[0].tolist()
    return {"lead_id": req.lead_id, "label": pred, "probs": probs}

if __name__ == "__main__":
    uvicorn.run("lead_triage:app", host="0.0.0.0", port=8101, reload=True)
