# 🏥 Hospital Management System - Full Stack FastAPI Assignment

This project is a complete Full Stack Hospital Management System developed as part of the FastAPI evaluation assignment.  
The application manages Doctors, Patients, Appointments, Patient File Uploads, and includes a React-based frontend dashboard integrated with FastAPI backend APIs.

---

## 🚀 Project Objective

The objective of this assignment is to build and extend a FastAPI backend into a complete full-stack application by implementing:

- Doctor Management Module
- Patient Management Module
- Appointment Booking Module
- Authentication Module
- File Upload Module
- React Frontend Dashboard
- Real-time WebSocket Notifications
- Proper Modular Folder Structure
- SQLite Database Integration

---

## 🛠️ Tech Stack Used

### Backend
- Python 3.11
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn
- JWT Authentication
- WebSockets

### Frontend
- React JS
- Axios
- CSS

---

## 📁 Backend Features Implemented

### 👨‍⚕️ Doctor Module
- Create Doctor
- View All Doctors
- Get Doctor by ID
- Update Doctor
- Delete Doctor
- Filter Doctors by Specialization
- Activate (or) Deactivate Doctor

### 🧑‍🤝‍🧑 Patient Module
- Create Patient
- View All Patients
- Update Patient
- Delete Patient
- Search Patient by Name / Phone

### 📅 Appointment Module
- Book Appointment
- View All Appointments
- Get Appointment by ID
- Get Appointments by Doctor
- Get Appointments by Patient
- Cancel Appointment

### 🔐 Authentication Module
- JWT Based Login
- Protected APIs using Token Authentication

### 📂 Patient File Upload Module
- Upload Patient Reports/Documents
- View Uploaded Files
- Download Files

### 📡 WebSocket Module
- Real-time notification when new appointment is created

---

## 🖥️ Frontend Features Implemented

A React-based frontend dashboard is created to interact with backend APIs.

### Frontend Includes:
- Dashboard UI
- Doctors Listing
- Patients Listing
- Appointments Listing
- File Upload Interface
- API Integration using Axios

---

## 🗄️ Database Used

SQLite database is used for storing:

- Doctors
- Patients
- Appointments
- Uploaded File Metadata

Database file:

hospital.db

---

## 📂 Project Folder Structure

### Backend

backend/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── routers/
│   │   ├── doctors.py
│   │   ├── patients.py
│   │   ├── appointments.py
│   │   └── reports.py
│   ├── services/
│   └── uploads/
│
└── requirements.txt


### Frontend

frontend/
│
├── src/
│   ├── components/
│   │   ├── Doctors.js
│   │   ├── Patients.js
│   │   └── Appointments.js
│   ├── App.js
│   ├── App.css
│   └── index.js
│
└── package.json

---

## ▶️ How to Run Backend

### Install Backend Dependencies

pip install -r requirements.txt

### Run Backend Server

python -m uvicorn app.main:app --reload

Backend runs on:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

---

## ▶️ How to Run Frontend

### Install Frontend Dependencies

npm install

### Run React Frontend

npm start

Frontend runs on:

http://localhost:3000

---

## 🔑 Sample Login Credentials

Username: admin  
Password: admin123

---

## 📌 API Endpoints Covered

### Doctors
- POST /doctors
- GET /doctors
- GET /doctors/{id}
- PUT /doctors/{id}
- DELETE /doctors/{id}

### Patients
- POST /patients
- GET /patients
- PUT /patients/{id}
- DELETE /patients/{id}

### Appointments
- POST /appointments
- GET /appointments
- GET /appointments/{id}
- PUT /appointments/{id}/cancel

### Reports
- POST /patients/{id}/upload
- GET /patients/{id}/files

---

## ✅ Assignment Completion Summary

This project successfully completes all three levels of the given assignment:

### Task 1:
Basic FastAPI CRUD APIs for Doctors and Patients

### Task 2:
Advanced Backend with Authentication, SQLite, ORM, File Upload, WebSockets

### Task 3:
Frontend Integration with React and API Consumption

---

