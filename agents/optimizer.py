# agents/optimizer.py
import pandas as pd
import numpy as np
from fastapi import FastAPI
import uvicorn

DATA_DIR = "../data"
app = FastAPI()

def build_stats(campaign_id):
    # build alpha/beta per variant from campaign_daily + interactions
    # use interactions to count conversions per variant (if present)
    variants = pd.read_csv(f"{DATA_DIR}/ab_variants.csv")
    interactions = pd.read_csv(f"{DATA_DIR}/interactions.csv")
    camp_vars = variants[variants['campaign_id']==campaign_id]
    stats = {}
    for _,v in camp_vars.iterrows():
        vid = v['variant_id']
        seg = interactions[interactions['variant_id']==vid]
        trials = len(seg)
        conversions = seg[seg['event_type'].str.contains('conversion|converted|demo_booked', na=False)].shape[0] if 'event_type' in seg.columns else 0
        stats[vid] = {"alpha": 1 + conversions, "beta": 1 + max(0, trials - conversions)}
    return stats

@app.get("/choose_variant/{campaign_id}")
def choose_variant(campaign_id: str):
    stats = build_stats(campaign_id)
    if not stats:
        return {"error": "no variants found"}
    best_v, best_s = None, -1
    for v, p in stats.items():
        sample = np.random.beta(p['alpha'], p['beta'])
        if sample > best_s:
            best_s = sample
            best_v = v
    return {"campaign_id": campaign_id, "variant": best_v, "score": float(best_s), "stats": stats}

if __name__ == "__main__":
    uvicorn.run("optimizer:app", host="0.0.0.0", port=8103, reload=True)
