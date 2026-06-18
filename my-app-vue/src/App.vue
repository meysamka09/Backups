<template>
  <div class="app-container" :dir="$i18n.locale === 'fa' ? 'rtl' : 'ltr'">
    <!-- Top Bar -->
    <header class="top-bar">
      <div class="top-bar-inner">
        <div class="logo-section">
          <div class="logo-icon">
            <span class="logo-text">HF</span>
          </div>
          <div class="logo-title">
            <span class="title-main">HeramFlow</span>
            <span class="title-badge">Beta</span>
          </div>
        </div>

        <div class="time-section">
          <div class="time-date">{{ currentDate }}</div>
          <div class="time-clock">{{ currentTime }}</div>
        </div>

        <div class="action-section">
          <button @click="toggleLanguage" class="action-btn" :title="locale === 'fa' ? 'English' : 'فارسی'">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <circle cx="12" cy="12" r="10"/>
              <line x1="2" y1="12" x2="22" y2="12"/>
              <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
            </svg>
          </button>

          <div v-if="isAuthenticated" class="user-section">
            <router-link to="/profile" class="user-avatar" :title="$t('nav.profile')">
              {{ user?.username?.[0]?.toUpperCase() || 'U' }}
            </router-link>
            <button @click="logout" class="logout-btn">
              <svg class="logout-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4" stroke-linecap="round"/>
                <polyline points="16 17 21 12 16 7" stroke-linecap="round"/>
                <line x1="21" y1="12" x2="9" y2="12" stroke-linecap="round"/>
              </svg>
              <span>{{ $t('nav.logout') }}</span>
            </button>
          </div>
        </div>
      </div>
    </header>

    <!-- Navigation -->
    <nav v-if="isAuthenticated" class="nav-bar">
      <div class="nav-inner">
        <router-link to="/dashboard" class="nav-item" :class="{ active: $route.path === '/dashboard' }">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <rect x="3" y="3" width="7" height="7" rx="1"/>
            <rect x="14" y="3" width="7" height="7" rx="1"/>
            <rect x="14" y="14" width="7" height="7" rx="1"/>
            <rect x="3" y="14" width="7" height="7" rx="1"/>
          </svg>
          <span>{{ $t('nav.dashboard') }}</span>
        </router-link>
        <router-link to="/tasks" class="nav-item" :class="{ active: $route.path === '/tasks' }">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/>
            <path d="M9 12l2 2 4-4"/>
          </svg>
          <span>{{ $t('nav.tasks') }}</span>
        </router-link>
        <router-link to="/profile" class="nav-item" :class="{ active: $route.path === '/profile' }">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
          </svg>
          <span>{{ $t('nav.profile') }}</span>
        </router-link>
        <router-link to="/about" class="nav-item" :class="{ active: $route.path === '/about' }">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <circle cx="12" cy="12" r="10"/>
            <path d="M12 16v-4M12 8h.01"/>
          </svg>
          <span>{{ $t('nav.about') }}</span>
        </router-link>
        <router-link to="/teams" class="nav-item" :class="{ active: $route.path === '/teams' }">
          <svg class="nav-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2" stroke-linecap="round"/>
            <circle cx="9" cy="7" r="4" stroke-linecap="round"/>
            <path d="M23 21v-2a4 4 0 00-3-3.87" stroke-linecap="round"/>
            <path d="M16 3.13a4 4 0 010 7.75" stroke-linecap="round"/>
          </svg>
          <span>تیم‌ها</span>
        </router-link>
      </div>
    </nav>

    <!-- Main Content -->
    <main class="main-area">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from './stores/auth'
import { useI18n } from 'vue-i18n'

const router = useRouter()
const authStore = useAuthStore()
const { t, locale } = useI18n()
const isAuthenticated = computed(() => authStore.isAuthenticated)
const user = computed(() => authStore.user)
const currentTime = ref('')
const currentDate = ref('')
let timeInterval

const toggleLanguage = () => {
  const newLang = locale.value === 'fa' ? 'en' : 'fa'
  locale.value = newLang
  localStorage.setItem('lang', newLang)
  document.body.dir = newLang === 'fa' ? 'rtl' : 'ltr'
  updateDateTime()
}

const updateDateTime = () => {
  const lang = locale.value || 'fa'
  const now = new Date()
  currentTime.value = now.toLocaleTimeString(lang === 'fa' ? 'fa-IR' : 'en-US', { hour: '2-digit', minute: '2-digit' })
  currentDate.value = now.toLocaleDateString(lang === 'fa' ? 'fa-IR' : 'en-US', { weekday: 'short', month: 'short', day: 'numeric' })
}

const logout = () => {
  authStore.logout()
  router.push('/login')
}

onMounted(() => {
  const savedLang = localStorage.getItem('lang') || 'fa'
  locale.value = savedLang
  document.body.dir = savedLang === 'fa' ? 'rtl' : 'ltr'
  updateDateTime()
  timeInterval = setInterval(updateDateTime, 1000)
})

onUnmounted(() => {
  if (timeInterval) clearInterval(timeInterval)
})
</script>

<style scoped>
.app-container {
  min-height: 100vh;
}

.top-bar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid #e2e8f0;
  z-index: 100;
  padding: 12px 24px;
}

.top-bar-inner {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #3b82f6, #2563eb);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text {
  color: white;
  font-weight: bold;
  font-size: 18px;
}

.logo-title {
  display: flex;
  flex-direction: column;
}

.title-main {
  font-weight: bold;
  font-size: 16px;
  color: #1e293b;
}

.title-badge {
  font-size: 10px;
  color: #64748b;
}

.time-section {
  text-align: center;
}

.time-date {
  font-size: 11px;
  color: #64748b;
}

.time-clock {
  font-size: 18px;
  font-weight: 600;
  font-family: monospace;
  color: #1e293b;
}

.action-section {
  display: flex;
  align-items: center;
  gap: 12px;
}

.action-btn {
  background: none;
  border: none;
  cursor: pointer;
  padding: 8px;
  border-radius: 50%;
  color: #64748b;
  transition: all 0.2s;
}

.action-btn:hover {
  background: #f1f5f9;
  color: #3b82f6;
}

.user-section {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-avatar {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, #3b82f6, #2563eb);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: bold;
  text-decoration: none;
  transition: transform 0.2s;
}

.user-avatar:hover {
  transform: scale(1.05);
}

.logout-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  background: none;
  border: none;
  color: #ef4444;
  cursor: pointer;
  font-size: 13px;
  font-weight: 500;
  padding: 6px 12px;
  border-radius: 20px;
  transition: all 0.2s;
}

.logout-btn:hover {
  background: rgba(239, 68, 68, 0.1);
  transform: scale(1.02);
}

.logout-icon {
  width: 16px;
  height: 16px;
}

.nav-bar {
  position: fixed;
  top: 64px;
  left: 0;
  right: 0;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid #e2e8f0;
  z-index: 99;
}

.nav-inner {
  max-width: 1400px;
  margin: 0 auto;
  display: flex;
  gap: 8px;
  padding: 0 24px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  color: #64748b;
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  border-bottom: 2px solid transparent;
  transition: all 0.2s;
}

.nav-item:hover {
  color: #3b82f6;
}

.nav-item.active {
  color: #3b82f6;
  border-bottom-color: #3b82f6;
}

.nav-icon {
  width: 18px;
  height: 18px;
}

.main-area {
  padding-top: 116px;
  padding-left: 24px;
  padding-right: 24px;
  padding-bottom: 24px;
  max-width: 1400px;
  margin: 0 auto;
}

@media (max-width: 768px) {
  .top-bar {
    padding: 10px 16px;
  }
  
  .logo-title {
    display: none;
  }
  
  .time-section {
    display: none;
  }
  
  .nav-bar {
    top: 60px;
  }
  
  .nav-item span {
    display: none;
  }
  
  .nav-item {
    padding: 12px;
  }
  
  .main-area {
    padding-top: 108px;
    padding-left: 16px;
    padding-right: 16px;
  }
  
  .logout-btn span {
    display: none;
  }
  
  .logout-btn {
    padding: 8px;
  }
  
  .logout-icon {
    width: 18px;
    height: 18px;
  }
}
</style>
