<template>
  <div class="tasks-container">
    <!-- Add Task Section -->
    <div class="add-task-section glass-card">
      <div class="section-header">
        <div class="section-title">
          <div class="animated-icon pulse">
            <svg class="icon-plus-circle" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <circle cx="12" cy="12" r="10"/>
              <path d="M12 8v8M8 12h8" stroke-linecap="round"/>
            </svg>
          </div>
          <h2>{{ $t('tasks.addNew') }}</h2>
        </div>
      </div>
      
      <form @submit.prevent="addTask" class="add-task-form">
        <div class="form-row">
          <input 
            v-model="newTask.title" 
            type="text" 
            :placeholder="$t('tasks.taskTitle')"
            class="task-input"
            required
          />
          <textarea 
            v-model="newTask.description" 
            :placeholder="$t('tasks.description')"
            class="task-textarea"
            rows="2"
          ></textarea>
        </div>
        <div class="form-actions">
          <select v-model="newTask.priority" class="priority-select">
            <option value="low">{{ $t('tasks.lowPriority') }}</option>
            <option value="medium">{{ $t('tasks.mediumPriority') }}</option>
            <option value="high">{{ $t('tasks.highPriority') }}</option>
          </select>
          <button type="submit" class="add-btn">
            <svg class="plus-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M12 4v16m8-8H4" stroke-linecap="round"/>
            </svg>
            {{ $t('tasks.addTask') }}
          </button>
        </div>
      </form>
    </div>

    <!-- Tasks List -->
    <div class="tasks-list-section">
      <div class="section-title">
        <div class="animated-icon spin">
          <svg class="icon-list" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
            <line x1="8" y1="2" x2="8" y2="6"/>
            <line x1="16" y1="2" x2="16" y2="6"/>
            <line x1="3" y1="10" x2="21" y2="10"/>
          </svg>
        </div>
        <h2>{{ $t('tasks.title') }}</h2>
      </div>

      <!-- High Priority Tasks -->
      <div class="task-category glass-card" v-if="highPriorityTasks.length > 0">
        <div class="category-header high">
          <div class="category-title">
            <div class="animated-icon bounce">
              <svg class="icon-flag-red" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z" stroke-linecap="round"/>
                <line x1="4" y1="22" x2="4" y2="15" stroke-linecap="round"/>
              </svg>
            </div>
            <h3>{{ $t('dashboard.high') }}</h3>
            <span class="category-count">{{ highPriorityTasks.length }}</span>
          </div>
        </div>
        <div class="task-list">
          <div v-for="task in highPriorityTasks" :key="task.id" class="task-item">
            <div class="task-check">
              <input type="checkbox" :checked="task.completed" @change="toggleTask(task.id, !task.completed)">
            </div>
            <div class="task-info">
              <div :class="['task-name', task.completed && 'completed']">{{ task.title }}</div>
              <div v-if="task.description" class="task-desc">{{ task.description }}</div>
              <div class="task-meta">
                <span class="task-date">{{ formatDate(task.created_at) }}</span>
              </div>
              <div class="task-attachments">
                <button @click="openFileManager(task)" class="attach-btn">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M13.5 3H12H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8.5L13.5 3z" stroke-linecap="round"/>
                    <path d="M13 3v6h6" stroke-linecap="round"/>
                    <line x1="9" y1="13" x2="15" y2="13" stroke-linecap="round"/>
                    <line x1="9" y1="17" x2="13" y2="17" stroke-linecap="round"/>
                  </svg>
                  <span>پیوست‌ها</span>
                  <span v-if="task.attachments?.length" class="attach-count">{{ task.attachments.length }}</span>
                </button>
              </div>
            </div>
            <button @click="deleteTask(task.id)" class="task-delete">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" stroke-linecap="round"/>
              </svg>
            </button>
          </div>
        </div>
      </div>

      <!-- Medium Priority Tasks -->
      <div class="task-category glass-card" v-if="mediumPriorityTasks.length > 0">
        <div class="category-header medium">
          <div class="category-title">
            <div class="animated-icon bounce">
              <svg class="icon-flag-orange" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z" stroke-linecap="round"/>
                <line x1="4" y1="22" x2="4" y2="15" stroke-linecap="round"/>
              </svg>
            </div>
            <h3>{{ $t('dashboard.medium') }}</h3>
            <span class="category-count">{{ mediumPriorityTasks.length }}</span>
          </div>
        </div>
        <div class="task-list">
          <div v-for="task in mediumPriorityTasks" :key="task.id" class="task-item">
            <div class="task-check">
              <input type="checkbox" :checked="task.completed" @change="toggleTask(task.id, !task.completed)">
            </div>
            <div class="task-info">
              <div :class="['task-name', task.completed && 'completed']">{{ task.title }}</div>
              <div v-if="task.description" class="task-desc">{{ task.description }}</div>
              <div class="task-meta">
                <span class="task-date">{{ formatDate(task.created_at) }}</span>
              </div>
              <div class="task-attachments">
                <button @click="openFileManager(task)" class="attach-btn">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M13.5 3H12H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8.5L13.5 3z" stroke-linecap="round"/>
                    <path d="M13 3v6h6" stroke-linecap="round"/>
                    <line x1="9" y1="13" x2="15" y2="13" stroke-linecap="round"/>
                    <line x1="9" y1="17" x2="13" y2="17" stroke-linecap="round"/>
                  </svg>
                  <span>پیوست‌ها</span>
                  <span v-if="task.attachments?.length" class="attach-count">{{ task.attachments.length }}</span>
                </button>
              </div>
            </div>
            <button @click="deleteTask(task.id)" class="task-delete">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" stroke-linecap="round"/>
              </svg>
            </button>
          </div>
        </div>
      </div>

      <!-- Low Priority Tasks -->
      <div class="task-category glass-card" v-if="lowPriorityTasks.length > 0">
        <div class="category-header low">
          <div class="category-title">
            <div class="animated-icon bounce">
              <svg class="icon-flag-green" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z" stroke-linecap="round"/>
                <line x1="4" y1="22" x2="4" y2="15" stroke-linecap="round"/>
              </svg>
            </div>
            <h3>{{ $t('dashboard.low') }}</h3>
            <span class="category-count">{{ lowPriorityTasks.length }}</span>
          </div>
        </div>
        <div class="task-list">
          <div v-for="task in lowPriorityTasks" :key="task.id" class="task-item">
            <div class="task-check">
              <input type="checkbox" :checked="task.completed" @change="toggleTask(task.id, !task.completed)">
            </div>
            <div class="task-info">
              <div :class="['task-name', task.completed && 'completed']">{{ task.title }}</div>
              <div v-if="task.description" class="task-desc">{{ task.description }}</div>
              <div class="task-meta">
                <span class="task-date">{{ formatDate(task.created_at) }}</span>
              </div>
              <div class="task-attachments">
                <button @click="openFileManager(task)" class="attach-btn">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                    <path d="M13.5 3H12H7a2 2 0 00-2 2v14a2 2 0 002 2h10a2 2 0 002-2V8.5L13.5 3z" stroke-linecap="round"/>
                    <path d="M13 3v6h6" stroke-linecap="round"/>
                    <line x1="9" y1="13" x2="15" y2="13" stroke-linecap="round"/>
                    <line x1="9" y1="17" x2="13" y2="17" stroke-linecap="round"/>
                  </svg>
                  <span>پیوست‌ها</span>
                  <span v-if="task.attachments?.length" class="attach-count">{{ task.attachments.length }}</span>
                </button>
              </div>
            </div>
            <button @click="deleteTask(task.id)" class="task-delete">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" stroke-linecap="round"/>
              </svg>
            </button>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-if="filteredTasks.length === 0" class="empty-state glass-card">
        <div class="animated-icon empty-float">
          <svg class="icon-empty" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
            <line x1="16" y1="2" x2="16" y2="6"/>
            <line x1="8" y1="2" x2="8" y2="6"/>
            <line x1="3" y1="10" x2="21" y2="10"/>
            <circle cx="12" cy="15" r="2"/>
            <line x1="12" y1="15" x2="12" y2="10"/>
          </svg>
        </div>
        <h3>{{ $t('tasks.noTasks') }}</h3>
        <p>{{ $t('tasks.addNew') }}</p>
      </div>
    </div>

    <!-- File Manager Modal -->
    <div v-if="selectedTask" class="modal-overlay" @click="closeFileManager">
      <div class="modal-container glass-card" @click.stop>
        <div class="modal-header">
          <h3>مدیریت فایل‌ها - {{ selectedTask.title }}</h3>
          <button @click="closeFileManager" class="close-modal">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M6 18L18 6M6 6l12 12" stroke-linecap="round"/>
            </svg>
          </button>
        </div>
        <div class="modal-body">
          <FileUpload :taskId="selectedTask.id" @uploaded="onFileUploaded" @deleted="onFileDeleted" />
        </div>
      </div>
    </div>

    <!-- Toast Message -->
    <div v-if="message" :class="['toast', messageType]">
      {{ message }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import FileUpload from '../components/FileUpload.vue'

const { t } = useI18n()
const authStore = useAuthStore()
const tasks = ref([])
const selectedTask = ref(null)
const message = ref('')
const messageType = ref('success')

const newTask = ref({
  title: '',
  description: '',
  priority: 'medium'
})

const showMessage = (msg, type) => {
  message.value = msg
  messageType.value = type === 'success' ? 'toast-success' : 'toast-error'
  setTimeout(() => { message.value = '' }, 3000)
}

const formatDate = (date) => {
  if (!date) return ''
  return new Date(date).toLocaleDateString()
}

const highPriorityTasks = computed(() => tasks.value.filter(t => t.priority === 'high'))
const mediumPriorityTasks = computed(() => tasks.value.filter(t => t.priority === 'medium'))
const lowPriorityTasks = computed(() => tasks.value.filter(t => t.priority === 'low'))
const filteredTasks = computed(() => tasks.value)

const loadTasks = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/tasks/', {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    tasks.value = response.data
  } catch (error) {
    console.error(error)
  }
}

const addTask = async () => {
  if (!newTask.value.title.trim()) return
  
  try {
    const response = await axios.post('http://127.0.0.1:8000/tasks/', newTask.value, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    tasks.value.unshift(response.data)
    newTask.value = { title: '', description: '', priority: 'medium' }
    showMessage('✅ ' + t('tasks.addTask') + ' ' + t('messages.success'), 'success')
  } catch (error) {
    showMessage('❌ ' + t('messages.error'), 'error')
  }
}

const toggleTask = async (taskId, completed) => {
  try {
    await axios.put(`http://127.0.0.1:8000/tasks/${taskId}`, { completed }, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadTasks()
    showMessage('✅ ' + t('messages.statusChanged'), 'success')
  } catch (error) {
    showMessage('❌ ' + t('messages.error'), 'error')
  }
}

const deleteTask = async (taskId) => {
  if (confirm(t('tasks.deleteConfirm'))) {
    try {
      await axios.delete(`http://127.0.0.1:8000/tasks/${taskId}`, {
        headers: { Authorization: `Bearer ${authStore.token}` }
      })
      await loadTasks()
      showMessage('✅ ' + t('messages.deleted'), 'success')
    } catch (error) {
      showMessage('❌ ' + t('messages.error'), 'error')
    }
  }
}

const openFileManager = (task) => {
  selectedTask.value = task
  document.body.style.overflow = 'hidden'
}

const closeFileManager = () => {
  selectedTask.value = null
  document.body.style.overflow = ''
}

const onFileUploaded = () => {
  loadTasks()
  showMessage('✅ فایل با موفقیت آپلود شد', 'success')
}

const onFileDeleted = () => {
  loadTasks()
  showMessage('✅ فایل با موفقیت حذف شد', 'success')
}

onMounted(() => {
  loadTasks()
})
</script>

<style scoped>
.tasks-container {
  max-width: 1000px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

/* SVG Icons */
.icon-plus-circle, .icon-list, .icon-flag-red, .icon-flag-orange, .icon-flag-green, .icon-empty {
  width: 22px;
  height: 22px;
}

/* Animated Icons */
.animated-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.animated-icon.pulse {
  animation: pulse 1.5s ease-in-out infinite;
}

.animated-icon.bounce {
  animation: bounce 1s ease-in-out infinite;
}

.animated-icon.spin {
  animation: spin 3s linear infinite;
}

.animated-icon.empty-float {
  animation: float 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.05); }
}

@keyframes bounce {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-3px); }
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-5px); }
}

/* Section Header */
.section-header {
  margin-bottom: 16px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
}

.section-title h2 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0;
}

/* Add Task Section */
.add-task-section {
  padding: 24px;
}

.add-task-form {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.task-input {
  padding: 12px 16px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  font-size: 14px;
  transition: all 0.2s;
  width: 100%;
  background: var(--input-bg);
  color: var(--text-primary);
}

.task-input:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.task-textarea {
  padding: 12px 16px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  font-size: 14px;
  resize: vertical;
  width: 100%;
  background: var(--input-bg);
  color: var(--text-primary);
}

.form-actions {
  display: flex;
  gap: 12px;
}

.priority-select {
  padding: 10px 16px;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  font-size: 13px;
  background: var(--input-bg);
  color: var(--text-primary);
  cursor: pointer;
}

.add-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  background: var(--primary);
  color: white;
  border: none;
  border-radius: 12px;
  padding: 10px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.add-btn:hover {
  background: var(--primary-dark);
  transform: translateY(-2px);
}

.plus-icon {
  width: 18px;
  height: 18px;
}

/* Task Categories */
.task-category {
  margin-bottom: 24px;
  overflow: hidden;
}

.category-header {
  padding: 12px 20px;
  border-bottom: 1px solid var(--border-color);
}

.category-header.high { background: rgba(239, 68, 68, 0.05); }
.category-header.medium { background: rgba(245, 158, 11, 0.05); }
.category-header.low { background: rgba(16, 185, 129, 0.05); }

.category-title {
  display: flex;
  align-items: center;
  gap: 10px;
}

.category-title h3 {
  font-size: 15px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0;
}

.category-count {
  background: var(--border-color);
  padding: 2px 8px;
  border-radius: 20px;
  font-size: 12px;
  color: var(--text-secondary);
}

.task-list {
  padding: 0 20px;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 0;
  border-bottom: 1px solid var(--border-color);
  transition: all 0.2s;
}

.task-item:last-child {
  border-bottom: none;
}

.task-item:hover {
  background: var(--hover-bg);
  margin: 0 -8px;
  padding: 12px 8px;
  border-radius: 12px;
}

.task-check input {
  width: 18px;
  height: 18px;
  cursor: pointer;
  accent-color: var(--primary);
}

.task-info {
  flex: 1;
}

.task-name {
  font-size: 14px;
  font-weight: 500;
  color: var(--text-primary);
  margin-bottom: 4px;
}

.task-name.completed {
  text-decoration: line-through;
  color: var(--text-secondary);
}

.task-desc {
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 4px;
}

.task-meta {
  display: flex;
  gap: 12px;
  align-items: center;
}

.task-date {
  font-size: 10px;
  color: var(--text-secondary);
}

.task-delete {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 6px;
  border-radius: 8px;
  transition: all 0.2s;
}

.task-delete svg {
  width: 18px;
  height: 18px;
}

.task-delete:hover {
  color: #ef4444;
  background: #fee2e2;
}

/* Attachment Button */
.task-attachments {
  margin-top: 8px;
}

.attach-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: none;
  border: none;
  padding: 4px 10px;
  border-radius: 20px;
  font-size: 11px;
  color: var(--primary);
  cursor: pointer;
  transition: all 0.2s;
}

.attach-btn svg {
  width: 14px;
  height: 14px;
}

.attach-btn:hover {
  background: rgba(59, 130, 246, 0.1);
  transform: translateY(-1px);
}

.attach-count {
  background: var(--primary);
  color: white;
  border-radius: 10px;
  padding: 0 6px;
  font-size: 10px;
  margin-left: 4px;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-container {
  width: 90%;
  max-width: 550px;
  max-height: 80vh;
  overflow-y: auto;
  padding: 0;
  animation: fadeInUp 0.3s ease;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  border-bottom: 1px solid var(--border-color);
}

.modal-header h3 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0;
}

.close-modal {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 4px;
  border-radius: 8px;
  transition: all 0.2s;
}

.close-modal svg {
  width: 22px;
  height: 22px;
}

.close-modal:hover {
  background: var(--hover-bg);
  color: #ef4444;
}

.modal-body {
  padding: 20px;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* Toast */
.toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  padding: 10px 20px;
  border-radius: 40px;
  font-size: 13px;
  font-weight: 500;
  z-index: 1000;
  animation: slideIn 0.3s ease;
}

.toast-success {
  background: #10b981;
  color: white;
}

.toast-error {
  background: #ef4444;
  color: white;
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(100px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

/* Responsive */
@media (max-width: 640px) {
  .form-actions {
    flex-direction: column;
  }
  
  .task-list {
    padding: 0 12px;
  }
  
  .category-header {
    padding: 10px 16px;
  }
  
  .modal-container {
    width: 95%;
    max-height: 85vh;
  }
}
</style>