# services/mcp_server.py
from fastapi import FastAPI, Request, HTTPException, WebSocket
from fastapi.responses import JSONResponse
from datetime import datetime
import os, json, csv
from fastapi import Body

app = FastAPI()   # 👈 MUST exist at module level

LOG_DIR = "../data"
os.makedirs(LOG_DIR, exist_ok=True)

RESOURCES = {
    "leads": {"type":"csv","path":"..data/leads.csv"},
    "interactions": {"type":"csv","path":"../data/interactions.csv"},
    "graph": {"type":"file","path":"../data/semantic_kg_triples.csv"},
    "events": {"type":"file","path":"../data/transport_http_requests.csv"}
}


def log_jsonrpc(rpc_id, transport, method, params_bytes, duration_ms, status_code,
                source_agent_type, target_resource):
    out = {
        "rpc_id": rpc_id,
        "timestamp": datetime.utcnow().isoformat(),
        "transport": transport,
        "method": method,
        "params_bytes": params_bytes,
        "duration_ms": duration_ms,
        "status_code": status_code,
        "source_agent_type": source_agent_type,
        "target_resource": target_resource
    }
    fname = os.path.join(LOG_DIR, "mcp_jsonrpc_calls_log.jsonl")
    with open(fname, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(out) + "\n")


@app.get("/resource/{res_id}")
async def get_resource(res_id: str):
    key = res_id
    if key not in RESOURCES:
        raise HTTPException(status_code=404, detail="resource not found")
    return RESOURCES[key]


@app.post("/jsonrpc")
async def jsonrpc(body: dict = Body(...)):
    method = body.get("method")
    params = body.get("params")
    
    log_jsonrpc(
        "RPC-" + datetime.utcnow().strftime("%Y%m%d%H%M%S"),
        "HTTP",
        method,
        len(str(params)),
        10,
        200,
        params.get("source_agent_type", "unknown") if isinstance(params, dict) else "unknown",
        params.get("target_resource") if isinstance(params, dict) else ""
    )
    
    return JSONResponse({
        "jsonrpc": "2.0",
        "id": body.get("id"),
        "result": {"status": "ok", "method": method}
    })


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        try:
            req = json.loads(data)
            method = req.get("method")
            if method == "triage.classify":
                resp = {
                    "jsonrpc": "2.0",
                    "id": req.get("id"),
                    "result": {"label": "Campaign Qualified", "confidence": 0.8}
                }
                await websocket.send_text(json.dumps(resp))
            else:
                await websocket.send_text(json.dumps({
                    "jsonrpc": "2.0",
                    "id": req.get("id"),
                    "error": {"code": -32601, "message": "Method not found"}
                }))
        except Exception:
            await websocket.send_text(json.dumps({
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": "Parse error"}
            }))

