import os
from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    ForeignKey,
    Text
)

from sqlalchemy.orm import (
    declarative_base,
    sessionmaker,
    relationship,
    Session
)


# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

DATABASE_URL = os.getenv("DATABASE_URL")

CAMPUS_CODE = os.getenv("CAMPUS_CODE")
API_VERSION = os.getenv("API_VERSION")
API_BASE_PATH = os.getenv("API_BASE_PATH")

IMAGE_QUALITY = int(os.getenv("IMAGE_QUALITY"))


# ==========================================
# Validate Group Configuration
# ==========================================

EXPECTED_CAMPUS = "CAM-FW-13"

if CAMPUS_CODE != EXPECTED_CAMPUS:
    raise RuntimeError(
        f"Invalid Campus Code: {CAMPUS_CODE}. Expected {EXPECTED_CAMPUS}"
    )


# ==========================================
# Database
# ==========================================

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()
# ==========================================
# Database Models
# ==========================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    fullname = Column(String(100), nullable=False)
    matric_number = Column(String(30), unique=True, nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    sent_messages = relationship(
        "Message",
        foreign_keys="Message.sender_id",
        back_populates="sender"
    )

    received_messages = relationship(
        "Message",
        foreign_keys="Message.receiver_id",
        back_populates="receiver"
    )


class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    sender_id = Column(Integer, ForeignKey("users.id"))
    receiver_id = Column(Integer, ForeignKey("users.id"))

    message = Column(Text)
    image_path = Column(String(255), nullable=True)

    is_read = Column(Boolean, default=False)

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    sender = relationship(
        "User",
        foreign_keys=[sender_id],
        back_populates="sent_messages"
    )

    receiver = relationship(
        "User",
        foreign_keys=[receiver_id],
        back_populates="received_messages"
    )
# ==========================================
# Database Dependency
# ==========================================

def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# ==========================================
# Lifespan Events
# ==========================================

# ==========================================
# Lifespan Events
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("\n===================================")
    print("CampusConnect Backend Starting...")
    print(f"Campus Code : {CAMPUS_CODE}")
    print(f"API Version : {API_VERSION}")
    print("===================================\n")

    Base.metadata.create_all(bind=engine)

    yield

    print("\nServer shutting down...\n")

# ==========================================
# FastAPI App
# ==========================================

app = FastAPI(
    title="CampusConnect Backend",
    version="1.0.0",
    description="Backend API for Group 13 Software Engineering Project",
    lifespan=lifespan
)


# ==========================================
# CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# Root Endpoint
# ==========================================

@app.get("/")
def home():
    return {
        "message": "CampusConnect Backend Running",
        "campus": CAMPUS_CODE,
        "version": API_VERSION
    }


# ==========================================
# Health Endpoint
# ==========================================

@app.get(f"{API_BASE_PATH}/health")
def health():
    return {
        "status": "running",
        "campus_code": CAMPUS_CODE,
        "api_version": API_VERSION,
        "time": datetime.now()
    }