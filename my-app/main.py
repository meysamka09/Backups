from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routers import auth, task, upload, attachment, team, user, chat, team
from app.database.database import engine, Base
import os

# ایجاد جدول‌های دیتابیس
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="سیستم احراز هویت API",
    description="سیستم کامل احراز هویت با JWT",
    version="3.0.0"
)

# تنظیمات CORS - باز برای همه دامنه‌ها
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# ایجاد پوشه static/avatars
os.makedirs("static/avatars", exist_ok=True)

# سرویس فایل‌های استاتیک با تنظیمات خاص
app.mount("/static", StaticFiles(directory="static", html=False), name="static")

# ثبت روترها
app.include_router(auth.router)
app.include_router(task.router)
app.include_router(upload.router)
app.include_router(attachment.router)
app.include_router(team.router)
app.include_router(user.router)
app.include_router(chat.router)
app.include_router(team.router)
app.include_router(user.router)
app.include_router(chat.router)

@app.get("/")
def root():
    return {
        "message": "به سیستم احراز هویت خوش آمدید",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "connected"}