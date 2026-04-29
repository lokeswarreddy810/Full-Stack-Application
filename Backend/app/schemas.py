from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True

class PatientCreate(BaseModel):
    name: str
    age: int = Field(..., gt=0)
    phone: str

class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    appointment_date: datetime

class Login(BaseModel):
    username: str
    password: str