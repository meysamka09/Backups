from fastapi import APIRouter, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.models.team import Team
from app.models.chat_room import ChatRoom
from app.models.chat_message import ChatMessage
from app.utils.jwt import verify_token
from typing import List
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/chat", tags=["Chat"])
security = HTTPBearer()

# WebSocket connections manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: dict = {}

    async def connect(self, websocket: WebSocket, room_id: int):
        await websocket.accept()
        if room_id not in self.active_connections:
            self.active_connections[room_id] = []
        self.active_connections[room_id].append(websocket)

    def disconnect(self, websocket: WebSocket, room_id: int):
        if room_id in self.active_connections:
            self.active_connections[room_id].remove(websocket)

    async def broadcast(self, message: dict, room_id: int):
        if room_id in self.active_connections:
            for connection in self.active_connections[room_id]:
                try:
                    await connection.send_json(message)
                except:
                    pass

manager = ConnectionManager()

def get_current_user_from_token(token: str, db: Session):
    payload = verify_token(token)
    if payload is None:
        return None
    username = payload.get("sub")
    user = db.query(User).filter(User.username == username).first()
    return user

class MessageCreate(BaseModel):
    message: str

class MessageResponse(BaseModel):
    id: int
    user_id: int
    username: str
    message: str
    created_at: str

@router.get("/rooms/{team_id}")
def get_or_create_room(
    team_id: int,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    current_user = get_current_user_from_token(token, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    # بررسی دسترسی به تیم
    team = db.query(Team).filter(Team.id == team_id).first()
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    
    # ایجاد اتاق چت اگر وجود نداشت
    room = db.query(ChatRoom).filter(ChatRoom.team_id == team_id).first()
    if not room:
        room = ChatRoom(team_id=team_id)
        db.add(room)
        db.commit()
        db.refresh(room)
    
    return {"room_id": room.id}

@router.get("/messages/{room_id}", response_model=list[MessageResponse])
def get_messages(
    room_id: int,
    limit: int = 50,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    current_user = get_current_user_from_token(token, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    messages = db.query(ChatMessage).filter(
        ChatMessage.room_id == room_id
    ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
    
    messages.reverse()
    
    return [
        MessageResponse(
            id=m.id,
            user_id=m.user_id,
            username=m.user.username,
            message=m.message,
            created_at=m.created_at.strftime("%H:%M")
        )
        for m in messages
    ]

@router.websocket("/ws/{room_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    room_id: int,
    token: str,
    db: Session = Depends(get_db)
):
    # بررسی کاربر
    user = get_current_user_from_token(token, db)
    if not user:
        await websocket.close(code=1008)
        return
    
    await manager.connect(websocket, room_id)
    
    try:
        while True:
            data = await websocket.receive_text()
            
            # ذخیره پیام در دیتابیس
            message = ChatMessage(
                room_id=room_id,
                user_id=user.id,
                message=data
            )
            db.add(message)
            db.commit()
            db.refresh(message)
            
            # ارسال به همه در اتاق
            await manager.broadcast({
                "id": message.id,
                "user_id": user.id,
                "username": user.username,
                "message": data,
                "created_at": message.created_at.strftime("%H:%M"),
                "type": "message"
            }, room_id)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket, room_id)

@router.get("/room/{team_id}")
def get_room(
    team_id: int,
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    token = credentials.credentials
    current_user = get_current_user_from_token(token, db)
    if not current_user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    room = db.query(ChatRoom).filter(ChatRoom.team_id == team_id).first()
    if not room:
        room = ChatRoom(team_id=team_id)
        db.add(room)
        db.commit()
        db.refresh(room)
    
    return {"room_id": room.id}
