from fastapi import APIRouter, Depends, HTTPException, WebSocket
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.auth import verify_token
from app import models, schemas
from app.services.notification_service import notify

router = APIRouter(prefix="/appointments",tags=["Appointments"], dependencies=[Depends(verify_token)])

connections = []

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
async def create_appointment(data: dict, db: Session = Depends(get_db)):
    appt = models.Appointment(**data)
    db.add(appt)
    db.commit()
    db.refresh(appt)

    for conn in connections:
        await conn.send_text(f"New appointment booked! ID: {appt.id}")

    return appt

@router.get("/")
def list(db: Session = Depends(get_db)):
    return db.query(models.Appointment).all()

@router.get("/{appointment_id}")
def get(appointment_id: int, db: Session = Depends(get_db)):
    a = db.query(models.Appointment).get(appointment_id)
    if not a:
        raise HTTPException(404, "Not found")
    return a

@router.put("/{appointment_id}/cancel")
def cancel(appointment_id: int, db: Session = Depends(get_db)):
    a = db.query(models.Appointment).get(appointment_id)
    if not a:
        raise HTTPException(404, "Not found")

    a.status = "Cancelled"
    db.commit()
    return a

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connections.append(websocket)

    try:
        while True:
            await websocket.receive_text()  
    except:
        connections.remove(websocket)



