from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.auth import verify_token
from app import models, schemas
import pandas as pd

router = APIRouter(prefix="/doctors",tags=["Doctors"], dependencies=[Depends(verify_token)])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create(data: schemas.DoctorCreate, db: Session = Depends(get_db)):
    doc = models.Doctor(**data.dict())
    db.add(doc)
    db.commit()
    db.refresh(doc)
    return doc

@router.get("/")
def list(db: Session = Depends(get_db)):
    return db.query(models.Doctor).all()

@router.get("/{id}")
def get(id: int, db: Session = Depends(get_db)):
    doc = db.query(models.Doctor).get(id)
    if not doc:
        raise HTTPException(404, "Doctor not found")
    return doc

@router.put("/{id}")
def update(id: int, data: schemas.DoctorCreate, db: Session = Depends(get_db)):
    doc = db.query(models.Doctor).get(id)
    if not doc:
        raise HTTPException(404, "Doctor not found")

    for k, v in data.dict().items():
        setattr(doc, k, v)

    db.commit()
    return doc

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    doc = db.query(models.Doctor).get(id)
    if not doc:
        raise HTTPException(404, "Doctor not found")

    db.delete(doc)
    db.commit()
    return {"msg": "deleted"}