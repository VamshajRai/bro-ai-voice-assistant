from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.staticfiles import StaticFiles
import json
import os

app = FastAPI()
connected_clients = []

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected_clients.append(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        connected_clients.remove(websocket)


async def broadcast_state(state: str, text: str = ""):
    message = json.dumps({"state": state, "text": text})
    for client in connected_clients:
        try:
            await client.send_text(message)
        except Exception:
            pass


@app.post("/state")
async def update_state(request: Request):
    data = await request.json()
    await broadcast_state(data.get("state"), data.get("text", ""))
    return {"ok": True}


app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="static")