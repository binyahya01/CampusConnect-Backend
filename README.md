# CampusConnect Backend

A real-time messaging backend developed with **FastAPI** for the CampusConnect mobile application. This project was developed as a Software Engineering Group Project and provides secure authentication, messaging, image sharing, and real-time communication for students within a campus environment.

---

# Features

## Authentication
- User Registration
- User Login
- JWT Authentication
- Password Hashing (bcrypt)
- Protected Endpoints
- User Profile
- Logout

## Messaging
- Send Text Messages
- Send Image Messages
- Conversation History
- Read Receipts
- Real-time Messaging using WebSockets

## User Presence
- Online Status
- Last Seen Tracking

## Media
- Image Upload
- Static Image Serving

## Backend Utilities
- SQLite Database
- SQLAlchemy ORM
- Environment Variables (.env)
- Swagger API Documentation
- Health Check Endpoint

---

# Technologies Used

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn
- WebSockets
- Passlib (bcrypt)
- python-jose (JWT)
- Pydantic
- python-dotenv

---

# Project Structure

```
CampusConnect-Backend/
│
├── backups/
├── uploads/
├── __pycache__/
│
├── app.py
├── auth.py
├── database.py
├── message_routes.py
├── models.py
├── schemas.py
├── websocket_manager.py
│
├── campusconnect.db
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

---

# Installation

## Clone the repository

```bash
git clone <repository_url>
cd CampusConnect-Backend
```

---

## Create a Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

Example:

```env
SECRET_KEY=YOUR_SECRET_KEY

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60

DATABASE_URL=sqlite:///./campusconnect.db

CAMPUS_CODE=CAM-FW-13

API_VERSION=v3

API_BASE_PATH=/api/v3/fw/

IMAGE_QUALITY=60
```

---

# Running the Server

```bash
python -m uvicorn app:app --reload
```

The API will be available at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Authentication

| Method | Endpoint |
|---------|----------|
| POST | `/api/v3/fw/register` |
| POST | `/api/v3/fw/login` |
| GET | `/api/v3/fw/profile` |
| POST | `/api/v3/fw/logout` |

---

## Messaging

| Method | Endpoint |
|---------|----------|
| POST | `/api/v3/fw/messages/send` |
| GET | `/api/v3/fw/messages/conversation/{user_id}` |
| PATCH | `/api/v3/fw/messages/read/{message_id}` |
| POST | `/api/v3/fw/messages/upload` |
| POST | `/api/v3/fw/messages/send-image` |

---

## System

| Method | Endpoint |
|---------|----------|
| GET | `/` |
| GET | `/api/v3/fw/health` |

---

# WebSocket

Connect using

```
ws://127.0.0.1:8000/ws/{user_id}
```

This endpoint enables:

- Real-time messaging
- Online presence
- Instant notifications

---

# Database

SQLite is used for development.

Current tables include:

- Users
- Messages

---

# Security

- JWT Authentication
- Password Hashing with bcrypt
- Protected Routes
- Secure Password Storage
- Environment Variable Configuration

---

# Future Improvements

- Group Chats
- Typing Indicators
- Push Notifications
- Video and Audio Messages
- Message Reactions
- File Sharing
- Message Deletion
- Cloud Image Storage
- PostgreSQL Deployment
- Docker Support

---

# Developed For

Software Engineering Group Project

CampusConnect – Real-Time Student Messaging Platform

---

# Author

Developed by the CampusConnect Software Engineering Team Group 13.

---

# License

This project is developed for academic purposes.