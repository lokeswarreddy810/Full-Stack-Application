from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.auth import verify_token
from app import models, schemas
import os, shutil

router = APIRouter(prefix="/patients",tags=["Patients"], dependencies=[Depends(verify_token)])

UPLOAD_DIR = "app/uploads"

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: schemas.PatientCreate, db: Session = Depends(get_db)):
    p = models.Patient(**data.dict())
    db.add(p)
    db.commit()
    db.refresh(p)
    return p

@router.get("/")
def list(db: Session = Depends(get_db)):
    return db.query(models.Patient).all()

@router.get("/{patient_id}")
def get(patient_id: int, db: Session = Depends(get_db)):
    p = db.query(models.Patient).get(patient_id)
    if not p:
        raise HTTPException(404, "Patient not found")
    return p

@router.put("/{patient_id}")
def update(patient_id: int, data: schemas.PatientCreate, db: Session = Depends(get_db)):
    p = db.query(models.Patient).get(patient_id)
    if not p:
        raise HTTPException(404, "Patient not found")

    for k, v in data.dict().items():
        setattr(p, k, v)

    db.commit()
    return p

@router.delete("/{patient_id}")
def delete(patient_id: int, db: Session = Depends(get_db)):
    p = db.query(models.Patient).get(patient_id)
    if not p:
        raise HTTPException(404, "Patient not found")

    db.delete(p)
    db.commit()
    return {"msg": "deleted"}
