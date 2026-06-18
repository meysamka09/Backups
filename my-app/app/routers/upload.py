import os
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.models.user import User
from app.utils.jwt import verify_token
from datetime import datetime
import uuid
import shutil

router = APIRouter(prefix="/upload", tags=["Upload"])
security = HTTPBearer()

# پوشه ذخیره عکس‌ها - فقط یک پوشه استفاده کنیم
STATIC_DIR = "static/avatars"
os.makedirs(STATIC_DIR, exist_ok=True)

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

@router.post("/avatar")
async def upload_avatar(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # بررسی نوع فایل
    allowed_types = ["image/jpeg", "image/png", "image/jpg", "image/gif", "image/webp"]
    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only images are allowed (jpeg, png, jpg, gif, webp)"
        )
    
    # بررسی حجم فایل (حداکثر 5 مگابایت)
    content = await file.read()
    file_size = len(content)
    
    if file_size > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File too large. Maximum size is 5MB"
        )
    
    # ساخت نام یکتا برای فایل
    file_extension = file.filename.split(".")[-1]
    unique_filename = f"{uuid.uuid4().hex}_{datetime.now().timestamp()}.{file_extension}"
    file_path = os.path.join(STATIC_DIR, unique_filename)
    
    # ذخیره فایل
    with open(file_path, "wb") as buffer:
        buffer.write(content)
    
    # حذف عکس قدیمی اگر وجود داشته باشه
    if current_user.avatar_url:
        old_filename = current_user.avatar_url.split("/")[-1]
        old_file_path = os.path.join(STATIC_DIR, old_filename)
        if os.path.exists(old_file_path):
            os.remove(old_file_path)
    
    # آپدیت آدرس عکس در دیتابیس
    avatar_url = f"/static/avatars/{unique_filename}"
    current_user.avatar_url = avatar_url
    db.commit()
    
    return {"message": "Avatar uploaded successfully", "avatar_url": avatar_url}

@router.delete("/avatar")
def delete_avatar(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.avatar_url:
        filename = current_user.avatar_url.split("/")[-1]
        file_path = os.path.join(STATIC_DIR, filename)
        if os.path.exists(file_path):
            os.remove(file_path)
        
        current_user.avatar_url = None
        db.commit()
        return {"message": "Avatar deleted successfully"}
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="No avatar found"
    )

@router.get("/avatar/{user_id}")
def get_avatar_by_user_id(
    user_id: int,
    db: Session = Depends(get_db)
):
    """دریافت عکس پروفایل با آیدی کاربر"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user or not user.avatar_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Avatar not found"
        )
    
    filename = user.avatar_url.split("/")[-1]
    file_path = os.path.join(STATIC_DIR, filename)
    
    if os.path.exists(file_path):
        return FileResponse(file_path)
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Avatar file not found"
        )

@router.get("/avatar-file/{filename}")
def get_avatar_file(filename: str):
    """دریافت فایل عکس با نام"""
    file_path = f"/app/static/avatars/{filename}"
    if os.path.exists(file_path):
        return FileResponse(file_path)
    raise HTTPException(status_code=404, detail="File not found")
