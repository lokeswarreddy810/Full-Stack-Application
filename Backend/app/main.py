from fastapi import FastAPI, WebSocket, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.auth import create_token
from app.schemas import Login
from app.routers import doctors, patients, appointments, reports
from app.services.notification_service import connect, disconnect

app = FastAPI()

# ✅ CORS (allows frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to ["http://localhost:5173"] later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Create DB tables
Base.metadata.create_all(bind=engine)

# ✅ Login API
@app.post("/login")
def login(data: Login):
    if data.username == "admin" and data.password == "admin":
        return {"token": create_token(data.username)}
    raise HTTPException(status_code=401, detail="Invalid credentials")

# ✅ WebSocket (FIXED)
@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()  # 🔥 VERY IMPORTANT (fixes network error)

    await connect(ws)
    try:
        while True:
            await ws.receive_text()
    except Exception:
        disconnect(ws)

# ✅ Include routers
app.include_router(doctors.router)
app.include_router(patients.router)
app.include_router(appointments.router)
app.include_router(reports.router)