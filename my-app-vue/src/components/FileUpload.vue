<template>
  <div class="file-upload-container">
    <div class="upload-area" @dragover.prevent @drop.prevent="handleDrop" @click="triggerFileInput">
      <input type="file" ref="fileInput" @change="handleFileSelect" class="hidden-input" accept=".jpg,.jpeg,.png,.gif,.webp,.pdf,.doc,.docx,.txt,.zip" />
      <div class="upload-content">
        <svg class="upload-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
          <path d="M12 4v12m0 0l-3-3m3 3l3-3" stroke-linecap="round"/>
          <path d="M4 16v2a2 2 0 002 2h12a2 2 0 002-2v-2" stroke-linecap="round"/>
          <rect x="2" y="14" width="20" height="2" rx="1" />
        </svg>
        <p>برای آپلود کلیک کنید یا فایل را بکشید</p>
        <p class="upload-hint">حداکثر 10MB - فرمت‌های مجاز: تصاویر، PDF، DOC، TXT، ZIP</p>
      </div>
    </div>
    
    <div v-if="uploading" class="upload-progress">
      <div class="progress-bar">
        <div class="progress-fill" :style="{ width: `${progress}%` }"></div>
      </div>
      <span>{{ progress }}%</span>
    </div>
    
    <div v-if="attachments.length > 0" class="attachments-list">
      <div v-for="file in attachments" :key="file.id" class="attachment-item">
        <div class="attachment-info">
          <div class="attachment-icon">
            <svg v-if="isImage(file.file_type)" viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <rect x="2" y="2" width="20" height="20" rx="2" />
              <circle cx="8.5" cy="8.5" r="2.5" />
              <path d="M21 15l-5-4-3 3-4-4-5 5" />
            </svg>
            <svg v-else-if="file.file_type === 'application/pdf'" viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z" />
              <path d="M14 2v6h6" />
              <path d="M12 18v-4" />
              <path d="M9 14v4" />
              <path d="M15 14v4" />
            </svg>
            <svg v-else viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M13 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V9z" />
              <polyline points="13 2 13 9 20 9" />
            </svg>
          </div>
          <div class="file-details">
            <div class="file-name">{{ file.original_filename }}</div>
            <div class="file-meta">{{ formatFileSize(file.file_size) }} • {{ formatDate(file.created_at) }}</div>
          </div>
        </div>
        <div class="attachment-actions">
          <button @click="downloadFile(file.id)" class="download-btn" title="دانلود">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4" stroke-linecap="round"/>
              <polyline points="7 10 12 15 17 10" stroke-linecap="round"/>
              <line x1="12" y1="15" x2="12" y2="3" stroke-linecap="round"/>
            </svg>
          </button>
          <button @click="deleteFile(file.id)" class="delete-file-btn" title="حذف">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const props = defineProps({
  taskId: {
    type: Number,
    required: true
  }
})

const emit = defineEmits(['uploaded', 'deleted'])

const authStore = useAuthStore()
const fileInput = ref(null)
const attachments = ref([])
const uploading = ref(false)
const progress = ref(0)

const formatFileSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B'
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB'
  return (bytes / (1024 * 1024)).toFixed(1) + ' MB'
}

const formatDate = (date) => {
  return new Date(date).toLocaleDateString('fa-IR')
}

const isImage = (fileType) => {
  return fileType?.startsWith('image/')
}

const loadAttachments = async () => {
  try {
    const response = await axios.get(`http://127.0.0.1:8000/attachments/task/${props.taskId}`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    attachments.value = response.data
  } catch (error) {
    console.error(error)
  }
}

const triggerFileInput = () => {
  fileInput.value.click()
}

const handleFileSelect = async (event) => {
  const file = event.target.files[0]
  if (file) {
    await uploadFile(file)
  }
}

const handleDrop = async (event) => {
  const file = event.dataTransfer.files[0]
  if (file) {
    await uploadFile(file)
  }
}

const uploadFile = async (file) => {
  const formData = new FormData()
  formData.append('file', file)
  
  uploading.value = true
  progress.value = 0
  
  try {
    const response = await axios.post(`http://127.0.0.1:8000/attachments/upload/${props.taskId}`, formData, {
      headers: {
        Authorization: `Bearer ${authStore.token}`,
        'Content-Type': 'multipart/form-data'
      },
      onUploadProgress: (progressEvent) => {
        if (progressEvent.total) {
          progress.value = Math.round((progressEvent.loaded * 100) / progressEvent.total)
        }
      }
    })
    
    await loadAttachments()
    emit('uploaded', response.data)
  } catch (error) {
    console.error(error)
    alert(error.response?.data?.detail || 'خطا در آپلود فایل')
  } finally {
    uploading.value = false
    progress.value = 0
    if (fileInput.value) fileInput.value.value = ''
  }
}

const downloadFile = async (attachmentId) => {
  try {
    const response = await axios.get(`http://127.0.0.1:8000/attachments/download/${attachmentId}`, {
      headers: { Authorization: `Bearer ${authStore.token}` },
      responseType: 'blob'
    })
    
    const url = window.URL.createObjectURL(new Blob([response.data]))
    const link = document.createElement('a')
    link.href = url
    
    const attachment = attachments.value.find(a => a.id === attachmentId)
    const filename = attachment?.original_filename || 'download'
    link.setAttribute('download', filename)
    
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)
    
  } catch (error) {
    console.error(error)
    alert('خطا در دانلود فایل')
  }
}

const deleteFile = async (attachmentId) => {
  if (!confirm('آیا از حذف این فایل مطمئن هستید؟')) return
  
  try {
    await axios.delete(`http://127.0.0.1:8000/attachments/${attachmentId}`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadAttachments()
    emit('deleted', attachmentId)
  } catch (error) {
    console.error(error)
    alert('خطا در حذف فایل')
  }
}

watch(() => props.taskId, () => {
  if (props.taskId) {
    loadAttachments()
  }
}, { immediate: true })
</script>

<style scoped>
.file-upload-container {
  margin-top: 16px;
}

.upload-area {
  border: 2px dashed var(--border-color);
  border-radius: 16px;
  padding: 32px;
  text-align: center;
  cursor: pointer;
  transition: all 0.2s;
  background: var(--hover-bg);
}

.upload-area:hover {
  border-color: var(--primary);
  background: rgba(59, 130, 246, 0.05);
}

.upload-icon {
  width: 48px;
  height: 48px;
  margin: 0 auto 12px;
  color: var(--primary);
}

.upload-content p {
  margin: 4px 0;
  color: var(--text-secondary);
}

.upload-hint {
  font-size: 11px;
  color: var(--text-secondary);
  opacity: 0.7;
}

.hidden-input {
  display: none;
}

.upload-progress {
  margin-top: 12px;
  display: flex;
  align-items: center;
  gap: 12px;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: var(--border-color);
  border-radius: 10px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: var(--primary);
  border-radius: 10px;
  transition: width 0.3s;
}

.attachments-list {
  margin-top: 16px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  max-height: 300px;
  overflow-y: auto;
}

.attachment-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 12px;
  background: var(--hover-bg);
  border-radius: 12px;
  transition: all 0.2s;
}

.attachment-item:hover {
  transform: translateX(4px);
}

.attachment-info {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
  overflow: hidden;
}

.attachment-icon {
  flex-shrink: 0;
}

.attachment-icon svg {
  width: 28px;
  height: 28px;
  color: var(--primary);
}

.file-details {
  flex: 1;
  min-width: 0;
}

.file-name {
  font-size: 13px;
  font-weight: 500;
  color: var(--text-primary);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.file-meta {
  font-size: 11px;
  color: var(--text-secondary);
}

.attachment-actions {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.download-btn, .delete-file-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 6px;
  border-radius: 8px;
  transition: all 0.2s;
}

.download-btn svg, .delete-file-btn svg {
  width: 18px;
  height: 18px;
}

.download-btn:hover {
  color: #3b82f6;
  background: rgba(59, 130, 246, 0.1);
}

.delete-file-btn:hover {
  color: #ef4444;
  background: #fee2e2;
}
</style>