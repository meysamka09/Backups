<template>
  <div class="max-w-4xl mx-auto">
    <div class="glass-card p-6">
      <h2 class="text-xl font-bold text-gray-800 dark:text-white mb-6 flex items-center gap-2">
        <svg class="w-6 h-6 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
        </svg>
        {{ $t('profile.myProfile') }}
      </h2>
      
      <div class="flex flex-col items-center mb-6">
        <div class="relative group">
          <img v-if="user?.avatar_url" :src="`http://127.0.0.1:8000${user.avatar_url}`" class="w-24 h-24 rounded-full object-cover border-4 border-blue-500 shadow-lg" />
          <div v-else class="w-24 h-24 rounded-full bg-gradient-to-r from-blue-500 to-indigo-600 flex items-center justify-center text-3xl text-white shadow-lg">
            {{ user?.username?.[0]?.toUpperCase() || '?' }}
          </div>
          <button @click="triggerFileInput" class="absolute bottom-0 right-0 bg-blue-500 text-white p-1.5 rounded-full shadow-lg hover:bg-blue-600 transition">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z"/>
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z"/>
            </svg>
          </button>
          <input type="file" ref="fileInput" class="hidden" accept="image/*" @change="uploadAvatar" />
        </div>
        
        <h3 class="text-xl font-bold mt-4">{{ user?.full_name || user?.username }}</h3>
        <p class="text-gray-500 dark:text-gray-400">@{{ user?.username }}</p>
        <p class="text-gray-500 dark:text-gray-400 text-sm mt-1">{{ user?.email }}</p>
      </div>
      
      <div class="border-t border-gray-200 dark:border-gray-700 pt-4 space-y-3">
        <div class="flex justify-between">
          <span class="text-gray-500 dark:text-gray-400">{{ $t('profile.fullName') }}</span>
          <span class="font-medium">{{ user?.full_name || '—' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-gray-500 dark:text-gray-400">{{ $t('profile.bio') }}</span>
          <span class="font-medium">{{ user?.bio || '—' }}</span>
        </div>
        <div class="flex justify-between">
          <span class="text-gray-500 dark:text-gray-400">{{ $t('profile.memberSince') }}</span>
          <span class="font-medium">{{ formatDate(user?.created_at) }}</span>
        </div>
      </div>
      
      <div class="flex gap-3 mt-6">
        <button @click="showEditModal = true" class="btn-primary flex-1">{{ $t('profile.editProfile') }}</button>
        <button @click="showPasswordModal = true" class="btn-secondary flex-1">{{ $t('profile.changePassword') }}</button>
      </div>
    </div>
    
    <!-- Edit Modal -->
    <div v-if="showEditModal" class="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="glass-card w-full max-w-md p-6">
        <h2 class="text-xl font-bold mb-4">{{ $t('profile.editProfile') }}</h2>
        <form @submit.prevent="updateProfile">
          <div class="mb-4">
            <label class="block text-sm mb-1">{{ $t('profile.fullName') }}</label>
            <input v-model="editForm.full_name" type="text" class="input-glass" />
          </div>
          <div class="mb-6">
            <label class="block text-sm mb-1">{{ $t('profile.bio') }}</label>
            <textarea v-model="editForm.bio" rows="3" class="input-glass" placeholder="Tell about yourself..."></textarea>
          </div>
          <div class="flex gap-3">
            <button type="submit" class="btn-primary flex-1">{{ $t('profile.save') }}</button>
            <button type="button" @click="showEditModal = false" class="btn-secondary">{{ $t('profile.cancel') }}</button>
          </div>
        </form>
      </div>
    </div>
    
    <!-- Password Modal -->
    <div v-if="showPasswordModal" class="fixed inset-0 bg-black/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="glass-card w-full max-w-md p-6">
        <h2 class="text-xl font-bold mb-4">{{ $t('profile.changePassword') }}</h2>
        <form @submit.prevent="changePassword">
          <div class="mb-4">
            <label class="block text-sm mb-1">{{ $t('profile.currentPassword') }}</label>
            <input v-model="passwordForm.old_password" type="password" class="input-glass" required />
          </div>
          <div class="mb-6">
            <label class="block text-sm mb-1">{{ $t('profile.newPassword') }}</label>
            <input v-model="passwordForm.new_password" type="password" class="input-glass" required />
          </div>
          <div class="flex gap-3">
            <button type="submit" class="btn-primary flex-1">{{ $t('profile.change') }}</button>
            <button type="button" @click="showPasswordModal = false" class="btn-secondary">{{ $t('profile.cancel') }}</button>
          </div>
        </form>
      </div>
    </div>
    
    <div v-if="message" :class="['fixed bottom-4 right-4 px-4 py-2 rounded-lg shadow-lg text-white z-50', messageType]">
      {{ message }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
const authStore = useAuthStore()
const user = computed(() => authStore.user)
const fileInput = ref(null)
const showEditModal = ref(false)
const showPasswordModal = ref(false)
const message = ref('')
const messageType = ref('bg-green-500')

const editForm = ref({ full_name: '', bio: '' })
const passwordForm = ref({ old_password: '', new_password: '' })

const showMessage = (msg, type) => {
  message.value = msg
  messageType.value = type === 'success' ? 'bg-green-500' : 'bg-red-500'
  setTimeout(() => { message.value = '' }, 3000)
}

const triggerFileInput = () => fileInput.value.click()

const uploadAvatar = async (event) => {
  const file = event.target.files[0]
  if (!file) return
  const formData = new FormData()
  formData.append('file', file)
  try {
    await axios.post('http://127.0.0.1:8000/upload/avatar', formData, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await authStore.fetchProfile()
    showMessage(t('profile.avatarUpdated'), 'success')
  } catch (error) { 
    showMessage(t('profile.avatarFailed'), 'error') 
  }
}

const updateProfile = async () => {
  try {
    await axios.put('http://127.0.0.1:8000/auth/profile', editForm.value, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await authStore.fetchProfile()
    showMessage(t('profile.profileUpdated'), 'success')
    showEditModal.value = false
  } catch (error) { 
    showMessage(t('profile.wrongPassword'), 'error') 
  }
}

const changePassword = async () => {
  try {
    await axios.post('http://127.0.0.1:8000/auth/change-password', passwordForm.value, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    showMessage(t('profile.passwordChanged'), 'success')
    showPasswordModal.value = false
    passwordForm.value = { old_password: '', new_password: '' }
  } catch (error) { 
    showMessage(t('profile.wrongPassword'), 'error') 
  }
}

const formatDate = (date) => {
  if (!date) return '—'
  return new Date(date).toLocaleDateString()
}

onMounted(() => {
  if (user.value) {
    editForm.value = { 
      full_name: user.value.full_name || '', 
      bio: user.value.bio || '' 
    }
  }
})
</script>