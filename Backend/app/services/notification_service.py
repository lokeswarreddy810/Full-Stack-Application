from fastapi import WebSocket

connections = []

async def connect(ws: WebSocket):
    await ws.accept()
    connections.append(ws)

def disconnect(ws: WebSocket):
    if ws in connections:
        connections.remove(ws)

async def notify(message: str):
    for ws in connections:
        await ws.send_text(message)