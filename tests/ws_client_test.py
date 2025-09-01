# ws_client_test.py
import asyncio, websockets, json
async def test():
    uri = "ws://localhost:8001/ws"
    async with websockets.connect(uri) as ws:
        req = {"jsonrpc":"2.0","id":1,"method":"triage.classify","params":{"text":"interested","lead_id":"L0000001"}}
        await ws.send(json.dumps(req))
        res = await ws.recv()
        print("resp:", res)
asyncio.run(test())
