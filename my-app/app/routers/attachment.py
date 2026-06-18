import os
import shutil
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.models.task import Task
from app.models.attachment import Attachment
from app.schemas.attachment import AttachmentResponse
from app.utils.jwt import verify_token
from datetime import datetime
import uuid

router = APIRouter(prefix="/attachments", tags=["Attachments"])
security = HTTPBearer()

UPLOAD_DIR = "uploads/task_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    username = payload.get("sub")
    user = db.query(User).filter(User.username == username).first()
    
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return user

@router.post("/upload/{task_id}")
async def upload_file(
    task_id: int,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # بررسی وجود تسک
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # بررسی نوع فایل
    allowed_types = ["image/jpeg", "image/png", "image/jpg", "image/gif", "image/webp", 
                     "application/pdf", "application/msword", "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                     "text/plain", "application/zip", "application/x-zip-compressed"]
    
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {file.content_type} not allowed"
        )
    
    # بررسی حجم فایل (حداکثر 10 مگابایت)
    content = await file.read()
    file_size = len(content)
    
    if file_size > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File too large. Maximum size is 10MB"
        )
    
    # ساخت نام یکتا برای فایل
    file_extension = file.filename.split(".")[-1] if "." in file.filename else ""
    unique_filename = f"{uuid.uuid4().hex}_{datetime.now().timestamp()}.{file_extension}" if file_extension else f"{uuid.uuid4().hex}_{datetime.now().timestamp()}"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    
    # ذخیره فایل
    with open(file_path, "wb") as buffer:
        buffer.write(content)
    
    # ذخیره در دیتابیس
    attachment = Attachment(
        filename=unique_filename,
        original_filename=file.filename,
        file_path=file_path,
        file_size=file_size,
        file_type=file.content_type,
        task_id=task_id,
        user_id=current_user.id
    )
    
    db.add(attachment)
    db.commit()
    db.refresh(attachment)
    
    return {
        "message": "File uploaded successfully",
        "attachment": {
            "id": attachment.id,
            "original_filename": attachment.original_filename,
            "file_size": attachment.file_size,
            "file_type": attachment.file_type,
            "created_at": attachment.created_at
        }
    }

@router.get("/task/{task_id}", response_model=list[AttachmentResponse])
def get_task_attachments(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # بررسی وجود تسک
    task = db.query(Task).filter(Task.id == task_id, Task.user_id == current_user.id).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    attachments = db.query(Attachment).filter(Attachment.task_id == task_id).all()
    return attachments

@router.delete("/{attachment_id}")
def delete_attachment(
    attachment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    attachment = db.query(Attachment).filter(Attachment.id == attachment_id).first()
    
    if not attachment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Attachment not found"
        )
    
    # بررسی دسترسی
    if attachment.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to delete this file"
        )
    
    # حذف فایل از دیسک
    if os.path.exists(attachment.file_path):
        os.remove(attachment.file_path)
    
    # حذف از دیتابیس
    db.delete(attachment)
    db.commit()
    
    return {"message": "File deleted successfully"}

@router.get("/download/{attachment_id}")
def download_attachment(
    attachment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # پیدا کردن فایل
    attachment = db.query(Attachment).filter(Attachment.id == attachment_id).first()
    
    if not attachment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found"
        )
    
    # بررسی دسترسی
    if attachment.user_id != current_user.id:
        # بررسی اینکه آیا کاربر به تسک دسترسی دارد
        task = db.query(Task).filter(Task.id == attachment.task_id).first()
        if not task or task.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to download this file"
            )
    
    # بررسی وجود فایل
    if not os.path.exists(attachment.file_path):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found on server"
        )
    
    # برگرداندن فایل برای دانلود
    from fastapi.responses import FileResponse
    return FileResponse(
        path=attachment.file_path,
        filename=attachment.original_filename,
        media_type='application/octet-stream'
    )
