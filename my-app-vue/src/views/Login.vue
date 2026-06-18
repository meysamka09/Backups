<template>
  <div class="login-container">
    <div class="login-card glass-card">
      <div class="login-header">
        <div class="login-icon">
          <span>HF</span>
        </div>
        <h2>{{ $t('auth.welcomeBack') }}</h2>
        <p>{{ $t('auth.signInToAccount') }}</p>
      </div>

      <form @submit.prevent="handleLogin" class="login-form">
        <div class="input-group">
          <input
            v-model="form.username_or_email"
            type="text"
            :placeholder="$t('auth.emailOrUsername')"
            class="input-glass"
            required
          />
        </div>

        <div class="input-group">
          <input
            v-model="form.password"
            type="password"
            :placeholder="$t('auth.password')"
            class="input-glass"
            required
          />
        </div>

        <button type="submit" :disabled="loading" class="btn-primary btn-full">
          {{ loading ? ($t('auth.signIn') + '...') : $t('auth.signIn') }}
        </button>
      </form>

      <div class="login-footer">
        <p>
          {{ $t('auth.noAccount') }}
          <router-link to="/register" class="register-link">{{ $t('auth.register') }}</router-link>
        </p>
      </div>

      <div v-if="error" class="error-message">
        {{ error }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
const router = useRouter()
const authStore = useAuthStore()
const loading = ref(false)
const error = ref('')

const form = ref({
  username_or_email: '',
  password: ''
})

const handleLogin = async () => {
  loading.value = true
  error.value = ''

  const result = await authStore.login(form.value)

  if (result.success) {
    router.push('/dashboard')
  } else {
    error.value = result.error
  }

  loading.value = false
}
</script>

<style scoped>
.login-container {
  min-height: 80vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.login-card {
  width: 100%;
  max-width: 420px;
  padding: 32px;
}

.login-header {
  text-align: center;
  margin-bottom: 32px;
}

.login-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px;
}

.login-icon span {
  color: white;
  font-size: 24px;
  font-weight: bold;
}

.login-header h2 {
  font-size: 24px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.login-header p {
  font-size: 14px;
  color: var(--text-secondary);
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.btn-full {
  width: 100%;
  margin-top: 8px;
}

.login-footer {
  text-align: center;
  margin-top: 24px;
  padding-top: 20px;
  border-top: 1px solid var(--border-color);
}

.login-footer p {
  font-size: 14px;
  color: var(--text-secondary);
}

.register-link {
  color: var(--primary);
  text-decoration: none;
  font-weight: 500;
}

.error-message {
  margin-top: 20px;
  padding: 12px;
  background: rgba(239, 68, 68, 0.1);
  border: 1px solid #ef4444;
  border-radius: 12px;
  color: #ef4444;
  font-size: 14px;
  text-align: center;
}
</style>