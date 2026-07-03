import os
from datetime import datetime
from contextlib import asynccontextmanager

from dotenv import load_dotenv

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles

from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine

# Import models so SQLAlchemy can create the tables
import models

from auth import router as auth_router
from message_routes import router as message_router
from auth import router as auth_router
from message_routes import router as message_router
from database import SessionLocal
from models import User
from websocket_manager import manager


# ==================================================
# LOAD ENVIRONMENT VARIABLES
# ==================================================

load_dotenv()

CAMPUS_CODE = os.getenv("CAMPUS_CODE")
API_VERSION = os.getenv("API_VERSION")
API_BASE_PATH = os.getenv("API_BASE_PATH")


# ==================================================
# LIFESPAN
# ==================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("\n======================================")
    print("CampusConnect Backend Starting...")
    print(f"Campus Code : {CAMPUS_CODE}")
    print(f"API Version : {API_VERSION}")
    print("======================================\n")

    Base.metadata.create_all(bind=engine)

    yield

    print("\nCampusConnect Backend Stopped.\n")


# ==================================================
# FASTAPI
# ==================================================

app = FastAPI(
    title="CampusConnect Backend",
    description="Group 13 Software Engineering Project",
    version="1.0.0",
    lifespan=lifespan
)


# ==================================================
# CORS
# ==================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ==================================================
# STATIC FILES
# ==================================================

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)

# ==================================================
# ROUTERS
# ==================================================

app.include_router(auth_router)
app.include_router(message_router)


# ==================================================
# ROOT
# ==================================================

@app.get("/")
def root():

    return {
        "message": "CampusConnect Backend Running",
        "campus": CAMPUS_CODE,
        "version": API_VERSION
    }


# ==================================================
# HEALTH
# ==================================================

@app.get(f"{API_BASE_PATH}/health")
def health():

    return {
        "status": "running",
        "time": datetime.utcnow(),
        "campus": CAMPUS_CODE,
        "version": API_VERSION
    }

   # ==================================================
# WEBSOCKET
# ==================================================

@app.websocket("/ws/{user_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    user_id: int
):
    db = SessionLocal()

    user = db.query(User).filter(User.id == user_id).first()

    if user:
        user.is_online = True
        db.commit()

    await manager.connect(user_id, websocket)

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:

        manager.disconnect(user_id)

        if user:
            user.is_online = False
            user.last_seen = datetime.utcnow()
            db.commit()

        db.close()