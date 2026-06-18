// API Base URL
const API_URL = 'http://localhost:8000';

// توابع اصلی
function showMessage(elementId, message, type) {
    const element = document.getElementById(elementId);
    if (!element) return;
    element.textContent = message;
    element.className = `message ${type}`;
    element.style.display = 'block';
    setTimeout(() => {
        element.style.display = 'none';
    }, 5000);
}

function logout() {
    // پاک کردن همه اطلاعات ذخیره شده
    localStorage.removeItem('authToken');
    localStorage.removeItem('refreshToken');
    
    // مخفی کردن پنل کاربری
    document.getElementById('authForms').style.display = 'block';
    document.getElementById('userPanel').style.display = 'none';
    document.getElementById('tokenStatus').style.display = 'none';
    
    // ریست کردن فرم‌ها
    document.getElementById('loginForm').reset();
    document.getElementById('registerForm').reset();
}

function showUserPanel() {
    document.getElementById('authForms').style.display = 'none';
    document.getElementById('userPanel').style.display = 'block';
    document.getElementById('tokenStatus').style.display = 'block';
}

function showTab(tabName) {
    document.getElementById('profileTab').style.display = 'none';
    document.getElementById('tasksTab').style.display = 'none';
    
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    
    if (tabName === 'profile') {
        document.getElementById('profileTab').style.display = 'block';
        document.querySelector('.tab-btn:first-child').classList.add('active');
        loadProfile();
    } else {
        document.getElementById('tasksTab').style.display = 'block';
        document.querySelector('.tab-btn:last-child').classList.add('active');
        loadTasks();
    }
}

// بارگذاری پروفایل
async function loadProfile() {
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/auth/profile`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('profileUsername').textContent = data.username;
            document.getElementById('profileEmail').textContent = data.email;
            document.getElementById('profileFullName').textContent = data.full_name || '—';
            document.getElementById('profileBio').textContent = data.bio || '—';
            document.getElementById('profileCreatedAt').textContent = new Date(data.created_at).toLocaleDateString('fa-IR');
            
            // آواتار
            if (data.avatar_url) {
                const avatarImg = document.getElementById('avatarImg');
                avatarImg.src = `${API_URL}${data.avatar_url}`;
                avatarImg.style.display = 'block';
                document.getElementById('avatarPlaceholder').style.display = 'none';
            } else {
                document.getElementById('avatarImg').style.display = 'none';
                document.getElementById('avatarPlaceholder').style.display = 'flex';
            }
            
            document.getElementById('updateFullName').value = data.full_name || '';
            document.getElementById('updateBio').value = data.bio || '';
        } else {
            logout();
        }
    } catch (error) {
        console.error(error);
        logout();
    }
}

// بارگذاری تسک‌ها
async function loadTasks() {
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/tasks/`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const tasks = await response.json();
        
        const tasksList = document.getElementById('tasksList');
        if (!tasksList) return;
        
        if (tasks.length === 0) {
            tasksList.innerHTML = '<p style="text-align: center;">هیچ تسکی وجود ندارد</p>';
            return;
        }
        
        tasksList.innerHTML = tasks.map(task => `
            <div class="task-item">
                <div>
                    <div class="task-title ${task.completed ? 'completed' : ''}">${task.title}</div>
                    ${task.description ? `<div class="task-description">${task.description}</div>` : ''}
                    <span class="task-priority priority-${task.priority}">${task.priority === 'low' ? 'کم' : task.priority === 'medium' ? 'متوسط' : 'زیاد'}</span>
                </div>
                <div>
                    <button onclick="toggleTask(${task.id}, ${!task.completed})" class="btn-complete">${task.completed ? 'بازگردانی' : 'انجام شد'}</button>
                    <button onclick="deleteTask(${task.id})" class="btn-delete">حذف</button>
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error(error);
    }
}

// اضافه کردن تسک
document.getElementById('addTaskForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    const taskData = {
        title: document.getElementById('taskTitle').value,
        description: document.getElementById('taskDescription').value || null,
        priority: document.getElementById('taskPriority').value
    };
    
    try {
        const response = await fetch(`${API_URL}/tasks/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(taskData)
        });
        
        if (response.ok) {
            showMessage('taskMessage', '✅ تسک اضافه شد!', 'success');
            document.getElementById('addTaskForm').reset();
            loadTasks();
        } else {
            showMessage('taskMessage', '❌ خطا در افزودن تسک', 'error');
        }
    } catch (error) {
        showMessage('taskMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// تغییر وضعیت تسک
window.toggleTask = async (taskId, completed) => {
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({ completed })
        });
        
        if (response.ok) loadTasks();
    } catch (error) {
        console.error(error);
    }
};

// حذف تسک
window.deleteTask = async (taskId) => {
    if (!confirm('آیا از حذف این تسک مطمئن هستید؟')) return;
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/tasks/${taskId}`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        if (response.ok) loadTasks();
    } catch (error) {
        console.error(error);
    }
};

// آپلود عکس
document.getElementById('uploadAvatarForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    const file = document.getElementById('avatarFile').files[0];
    if (!file) {
        showMessage('avatarMessage', 'لطفاً یک فایل انتخاب کنید', 'error');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch(`${API_URL}/upload/avatar`, {
            method: 'POST',
            headers: { 'Authorization': `Bearer ${token}` },
            body: formData
        });
        
        if (response.ok) {
            showMessage('avatarMessage', '✅ عکس آپلود شد!', 'success');
            loadProfile();
        } else {
            showMessage('avatarMessage', '❌ خطا در آپلود عکس', 'error');
        }
    } catch (error) {
        showMessage('avatarMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// حذف عکس
window.deleteAvatar = async () => {
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/upload/avatar`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        if (response.ok) {
            showMessage('avatarMessage', '✅ عکس حذف شد!', 'success');
            loadProfile();
        }
    } catch (error) {
        console.error(error);
    }
};

// ویرایش پروفایل
document.getElementById('updateProfileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    const updateData = {
        full_name: document.getElementById('updateFullName').value || null,
        bio: document.getElementById('updateBio').value || null
    };
    
    try {
        const response = await fetch(`${API_URL}/auth/profile`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(updateData)
        });
        
        if (response.ok) {
            showMessage('updateMessage', '✅ پروفایل به‌روزرسانی شد!', 'success');
            loadProfile();
        } else {
            showMessage('updateMessage', '❌ خطا در به‌روزرسانی', 'error');
        }
    } catch (error) {
        showMessage('updateMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// تغییر رمز
document.getElementById('changePasswordForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    const passwordData = {
        old_password: document.getElementById('oldPassword').value,
        new_password: document.getElementById('newPassword').value
    };
    
    try {
        const response = await fetch(`${API_URL}/auth/change-password`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(passwordData)
        });
        
        if (response.ok) {
            showMessage('passwordMessage', '✅ رمز عبور تغییر کرد!', 'success');
            document.getElementById('changePasswordForm').reset();
        } else {
            showMessage('passwordMessage', '❌ رمز قدیمی اشتباه است', 'error');
        }
    } catch (error) {
        showMessage('passwordMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// حذف حساب
window.deleteAccount = async () => {
    if (!confirm('⚠️ آیا از حذف حساب خود مطمئن هستید؟')) return;
    const token = localStorage.getItem('authToken');
    if (!token) return;
    
    try {
        const response = await fetch(`${API_URL}/auth/profile`, {
            method: 'DELETE',
            headers: { 'Authorization': `Bearer ${token}` }
        });
        
        if (response.ok) {
            showMessage('deleteMessage', '✅ حساب حذف شد!', 'success');
            setTimeout(() => logout(), 2000);
        }
    } catch (error) {
        console.error(error);
    }
};

// ثبت‌نام
document.getElementById('registerForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const userData = {
        email: document.getElementById('regEmail').value,
        username: document.getElementById('regUsername').value,
        password: document.getElementById('regPassword').value,
        full_name: document.getElementById('regFullName').value || null
    };
    
    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(userData)
        });
        
        if (response.ok) {
            showMessage('registerMessage', '✅ ثبت‌نام موفق! حالا وارد شوید.', 'success');
            document.getElementById('registerForm').reset();
        } else {
            const data = await response.json();
            showMessage('registerMessage', `❌ ${data.detail}`, 'error');
        }
    } catch (error) {
        showMessage('registerMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// ورود
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const loginData = {
        username_or_email: document.getElementById('loginUsername').value,
        password: document.getElementById('loginPassword').value
    };
    
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(loginData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // ذخیره توکن
            localStorage.setItem('authToken', data.access_token);
            localStorage.setItem('refreshToken', data.refresh_token);
            
            showMessage('loginMessage', '✅ ورود موفق!', 'success');
            
            // نمایش پنل کاربری
            setTimeout(() => {
                showUserPanel();
                showTab('profile');
            }, 500);
        } else {
            showMessage('loginMessage', `❌ ${data.detail}`, 'error');
        }
    } catch (error) {
        showMessage('loginMessage', '❌ خطا در ارتباط با سرور', 'error');
    }
});

// بررسی خودکار در شروع
if (localStorage.getItem('authToken')) {
    showUserPanel();
    showTab('profile');
}
