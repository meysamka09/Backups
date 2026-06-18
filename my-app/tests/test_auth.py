import pytest
from fastapi.testclient import TestClient

class TestAuth:
    
    def test_health_check(self, client: TestClient):
        """تست سلامت سرور"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy", "database": "connected"}
    
    def test_root_endpoint(self, client: TestClient):
        """تست صفحه اصلی"""
        response = client.get("/")
        assert response.status_code == 200
        assert "message" in response.json()
    
    def test_register_success(self, client: TestClient, test_user):
        """تست ثبت‌نام موفق"""
        response = client.post("/auth/register", json=test_user)
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == test_user["email"]
        assert data["username"] == test_user["username"]
        assert data["full_name"] == test_user["full_name"]
        assert "id" in data
    
    def test_register_duplicate_email(self, client: TestClient, test_user):
        """تست ثبت‌نام با ایمیل تکراری"""
        response = client.post("/auth/register", json=test_user)
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"]
    
    def test_register_duplicate_username(self, client: TestClient, test_user2):
        """تست ثبت‌نام با یوزرنیم تکراری"""
        response = client.post("/auth/register", json=test_user2)
        assert response.status_code == 200
        
        # تلاش برای ثبت‌نام با یوزرنیم تکراری
        duplicate_user = test_user2.copy()
        duplicate_user["email"] = "different@example.com"
        response = client.post("/auth/register", json=duplicate_user)
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"]
    
    def test_login_success(self, client: TestClient, test_user):
        """تست ورود موفق"""
        response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": test_user["password"]
        })
        assert response.status_code == 200
        data = response.json()
        assert "access_token" in data
        assert data["token_type"] == "bearer"
    
    def test_login_with_email(self, client: TestClient, test_user):
        """تست ورود با ایمیل"""
        response = client.post("/auth/login", json={
            "username_or_email": test_user["email"],
            "password": test_user["password"]
        })
        assert response.status_code == 200
        assert "access_token" in response.json()
    
    def test_login_wrong_password(self, client: TestClient, test_user):
        """تست ورود با رمز اشتباه"""
        response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": "wrongpassword"
        })
        assert response.status_code == 401
        assert "Incorrect credentials" in response.json()["detail"]
    
    def test_login_nonexistent_user(self, client: TestClient):
        """تست ورود با کاربر ناموجود"""
        response = client.post("/auth/login", json={
            "username_or_email": "nonexistent",
            "password": "123456"
        })
        assert response.status_code == 401
    
    def test_get_profile_without_token(self, client: TestClient):
        """تست دریافت پروفایل بدون توکن"""
        response = client.get("/auth/profile")
        assert response.status_code == 403
    
    def test_get_profile_with_token(self, client: TestClient, test_user):
        """تست دریافت پروفایل با توکن معتبر"""
        # اول لاگین کن
        login_response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": test_user["password"]
        })
        token = login_response.json()["access_token"]
        
        # دریافت پروفایل
        response = client.get(
            "/auth/profile",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["username"] == test_user["username"]
        assert data["email"] == test_user["email"]
    
    def test_update_profile(self, client: TestClient, test_user):
        """تست ویرایش پروفایل"""
        # لاگین
        login_response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": test_user["password"]
        })
        token = login_response.json()["access_token"]
        
        # ویرایش پروفایل
        update_data = {
            "full_name": "Updated Name",
            "bio": "This is my bio"
        }
        response = client.put(
            "/auth/profile",
            json=update_data,
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["full_name"] == "Updated Name"
        assert data["bio"] == "This is my bio"
    
    def test_change_password(self, client: TestClient, test_user):
        """تست تغییر رمز عبور"""
        # لاگین با رمز قدیمی
        login_response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": test_user["password"]
        })
        token = login_response.json()["access_token"]
        
        # تغییر رمز
        response = client.post(
            "/auth/change-password",
            json={
                "old_password": test_user["password"],
                "new_password": "newpassword789"
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        assert response.json()["message"] == "Password changed successfully"
        
        # لاگین با رمز جدید
        login_response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": "newpassword789"
        })
        assert login_response.status_code == 200
    
    def test_change_password_wrong_old(self, client: TestClient, test_user):
        """تست تغییر رمز با رمز قدیمی اشتباه"""
        # لاگین
        login_response = client.post("/auth/login", json={
            "username_or_email": test_user["username"],
            "password": "newpassword789"
        })
        token = login_response.json()["access_token"]
        
        # تغییر رمز با رمز قدیمی اشتباه
        response = client.post(
            "/auth/change-password",
            json={
                "old_password": "wrongpassword",
                "new_password": "anotherpassword"
            },
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 400
        assert "Incorrect old password" in response.json()["detail"]

class TestAuthenticationFlow:
    """تست سناریوی کامل احراز هویت"""
    
    def test_full_auth_flow(self, client: TestClient):
        """تست جریان کامل: ثبت‌نام → لاگین → پروفایل → خروج ضمنی"""
        
        # 1. ثبت‌نام
        register_data = {
            "email": "flow@example.com",
            "username": "flowuser",
            "password": "flow123",
            "full_name": "Flow User"
        }
        register_response = client.post("/auth/register", json=register_data)
        assert register_response.status_code == 200
        
        # 2. لاگین
        login_response = client.post("/auth/login", json={
            "username_or_email": "flowuser",
            "password": "flow123"
        })
        assert login_response.status_code == 200
        token = login_response.json()["access_token"]
        
        # 3. دریافت پروفایل
        profile_response = client.get(
            "/auth/profile",
            headers={"Authorization": f"Bearer {token}"}
        )
        assert profile_response.status_code == 200
        assert profile_response.json()["username"] == "flowuser"
        
        # 4. ویرایش پروفایل
        update_response = client.put(
            "/auth/profile",
            json={"full_name": "Updated Flow User", "bio": "Test bio"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert update_response.status_code == 200
        assert update_response.json()["full_name"] == "Updated Flow User"
