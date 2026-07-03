import os
import shutil
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.orm import Session

from database import get_db
from models import User, Message
from schemas import MessageCreate, MessageResponse
from auth import get_current_user
from websocket_manager import manager


router = APIRouter(
    prefix="/api/v3/fw/messages",
    tags=["Messages"]
)


# ==================================================
# SEND MESSAGE
# ==================================================

@router.post(
    "/send",
    response_model=MessageResponse
)
async def send_message(
    data: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    receiver = db.query(User).filter(
        User.id == data.receiver_id
    ).first()

    if receiver is None:
        raise HTTPException(
            status_code=404,
            detail="Receiver not found."
        )

    new_message = Message(
        sender_id=current_user.id,
        receiver_id=data.receiver_id,
        message=data.message,
        message_type="text"
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    await manager.send_personal_message(
        data.receiver_id,
        {
            "type": "new_message",
            "sender_id": current_user.id,
            "sender_name": current_user.fullname,
            "message": data.message,
            "timestamp": str(new_message.timestamp)
        }
    )

    return new_message


# ==================================================
# GET CONVERSATION
# ==================================================

@router.get(
    "/conversation/{user_id}",
    response_model=list[MessageResponse]
)
def get_conversation(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    messages = db.query(Message).filter(
        (
            (Message.sender_id == current_user.id) &
            (Message.receiver_id == user_id)
        ) |
        (
            (Message.sender_id == user_id) &
            (Message.receiver_id == current_user.id)
        )
    ).order_by(Message.timestamp.asc()).all()

    return messages


# ==================================================
# MARK MESSAGE AS READ
# ==================================================

@router.patch("/read/{message_id}")
def mark_message_as_read(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    message = db.query(Message).filter(
        Message.id == message_id
    ).first()

    if message is None:
        raise HTTPException(
            status_code=404,
            detail="Message not found."
        )

    # Only the receiver can mark the message as read
    if message.receiver_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You cannot modify this message."
        )

    message.is_read = True

    db.commit()

    return {
        "message": "Message marked as read."
    }

# ==================================================
# UPLOAD IMAGE
# ==================================================

@router.post("/upload")
async def upload_image(
    image: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):

    filename = f"{current_user.id}_{image.filename}"

    filepath = os.path.join(
        "uploads",
        filename
    )

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    return {
        "filename": filename,
        "image_url": f"/uploads/{filename}"
    }
# ==================================================
# SEND IMAGE MESSAGE
# ==================================================

@router.post(
    "/send-image",
    response_model=MessageResponse
)
async def send_image_message(
    receiver_id: int,
    image_url: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    receiver = db.query(User).filter(
        User.id == receiver_id
    ).first()

    if receiver is None:
        raise HTTPException(
            status_code=404,
            detail="Receiver not found."
        )

    new_message = Message(
        sender_id=current_user.id,
        receiver_id=receiver_id,
        message=None,
        image_path=image_url,
        message_type="image"
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    await manager.send_personal_message(
        receiver_id,
        {
            "type": "image_message",
            "sender_id": current_user.id,
            "sender_name": current_user.fullname,
            "image_url": image_url,
            "timestamp": str(new_message.timestamp)
        }
    )

    return new_message