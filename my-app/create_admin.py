#!/usr/bin/env python3
"""
این اسکریپت یک کاربر ادمین در دیتابیس ایجاد می‌کند
usage: python create_admin.py
"""

from app.database.database import SessionLocal
from app.models.user import User
from app.utils.hashing import hash_password

def create_admin():
    db = SessionLocal()
    
    # چک کردن وجود ادمین
    admin = db.query(User).filter(User.username == "admin").first()
    if admin:
        print("ادمین قبلاً وجود دارد!")
        return
    
    # ساختن ادمین جدید
    admin_user = User(
        email="admin@example.com",
        username="admin",
        hashed_password=hash_password("admin123456"),
        full_name="Administrator",
        bio="مدیر سیستم"
    )
    
    db.add(admin_user)
    db.commit()
    
    print("کاربر ادمین با موفقیت ساخته شد!")
    print("Username: admin")
    print("Password: admin123456")

if __name__ == "__main__":
    create_admin()
