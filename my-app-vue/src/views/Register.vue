<template>
  <div class="register-container">
    <div class="register-card glass-card">
      <div class="register-header">
        <div class="register-icon">
          <span>HF</span>
        </div>
        <h2>{{ $t('auth.createAccount') }}</h2>
        <p>{{ $t('auth.getStarted') }}</p>
      </div>

      <form @submit.prevent="handleRegister" class="register-form">
        <div class="input-group">
          <input
            v-model="form.email"
            type="email"
            :placeholder="$t('auth.email')"
            class="input-glass"
            required
          />
        </div>

        <div class="input-group">
          <input
            v-model="form.username"
            type="text"
            :placeholder="$t('auth.username')"
            class="input-glass"
            required
          />
        </div>

        <div class="input-group">
          <input
            v-model="form.full_name"
            type="text"
            :placeholder="$t('auth.fullName')"
            class="input-glass"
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
          {{ loading ? ($t('auth.signUp') + '...') : $t('auth.signUp') }}
        </button>
      </form>

      <div class="register-footer">
        <p>
          {{ $t('auth.hasAccount') }}
          <router-link to="/login" class="login-link">{{ $t('auth.login') }}</router-link>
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
  email: '',
  username: '',
  full_name: '',
  password: ''
})

const handleRegister = async () => {
  loading.value = true
  error.value = ''

  const result = await authStore.register(form.value)

  if (result.success) {
    router.push('/login')
  } else {
    error.value = result.error
  }

  loading.value = false
}
</script>

<style scoped>
.register-container {
  min-height: 80vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.register-card {
  width: 100%;
  max-width: 440px;
  padding: 32px;
}

.register-header {
  text-align: center;
  margin-bottom: 32px;
}

.register-icon {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px;
}

.register-icon span {
  color: white;
  font-size: 24px;
  font-weight: bold;
}

.register-header h2 {
  font-size: 24px;
  font-weight: 700;
  color: var(--text-primary);
  margin-bottom: 8px;
}

.register-header p {
  font-size: 14px;
  color: var(--text-secondary);
}

.register-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.btn-full {
  width: 100%;
  margin-top: 8px;
}

.register-footer {
  text-align: center;
  margin-top: 24px;
  padding-top: 20px;
  border-top: 1px solid var(--border-color);
}

.register-footer p {
  font-size: 14px;
  color: var(--text-secondary);
}

.login-link {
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