# utils/jsonrpc.py
import json
from typing import Any, Dict

def make_request(method: str, params: Dict[str,Any], id=1):
    return {"jsonrpc":"2.0","id": id, "method": method, "params": params}

def make_response(result: Any, id=1):
    return {"jsonrpc":"2.0","id": id, "result": result}

def make_error(code:int, message:str, id=None):
    return {"jsonrpc":"2.0","id": id, "error": {"code": code, "message": message}}

def try_parse(req_body: str):
    try:
        return json.loads(req_body)
    except Exception:
        return None
