<template>
  <div class="dashboard-container">
    <!-- Stats Section -->
    <div class="stats-section">
      <div class="section-title">
        <div class="animated-icon title-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
            <path d="M3 3v18h18" stroke-linecap="round"/>
            <path d="M18 17V9" stroke-linecap="round"/>
            <path d="M12 17V5" stroke-linecap="round"/>
            <path d="M6 17v-3" stroke-linecap="round"/>
          </svg>
        </div>
        <h2>{{ $t('dashboard.quickStats') }}</h2>
      </div>
      <div class="stats-grid">
        <div class="stat-card glass-card">
          <div class="stat-icon blue">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <path d="M8 7v10M12 7v10M16 7v10" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="stat-info">
            <span class="stat-value">{{ stats.totalTasks }}</span>
            <span class="stat-label">{{ $t('dashboard.totalTasks') }}</span>
          </div>
        </div>

        <div class="stat-card glass-card">
          <div class="stat-icon green">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="12" cy="12" r="10" />
              <path d="M8 12l3 3 6-6" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="stat-info">
            <span class="stat-value">{{ stats.completedTasks }}</span>
            <span class="stat-label">{{ $t('dashboard.completed') }}</span>
          </div>
        </div>

        <div class="stat-card glass-card">
          <div class="stat-icon orange">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="12" cy="12" r="10" />
              <path d="M12 6v6l4 2" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="stat-info">
            <span class="stat-value">{{ stats.pendingTasks }}</span>
            <span class="stat-label">{{ $t('dashboard.pending') }}</span>
          </div>
        </div>

        <div class="stat-card glass-card">
          <div class="stat-icon purple">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <path d="M12 2a10 10 0 1 0 10 10" stroke-linecap="round"/>
              <path d="M12 6v6l4 2" stroke-linecap="round"/>
              <path d="M16 2v4h4" stroke-linecap="round"/>
            </svg>
          </div>
          <div class="stat-info">
            <span class="stat-value">{{ stats.completionRate }}%</span>
            <span class="stat-label">{{ $t('dashboard.overallProgress') }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <Charts :tasks="allTasks" :stats="stats" />

    <!-- Recent Tasks Section -->
    <div class="recent-tasks-section">
      <div class="section-header">
        <div class="section-title">
          <div class="animated-icon title-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <rect x="3" y="4" width="18" height="18" rx="2" />
              <path d="M8 2v4M16 2v4M3 10h18" stroke-linecap="round"/>
            </svg>
          </div>
          <h2>{{ $t('dashboard.recentTasks') }}</h2>
        </div>
        <div class="header-actions">
          <div class="filter-dropdown-container">
            <button @click="toggleFilterMenu" class="filter-trigger-btn" :class="{ active: hasActiveFilters }">
              <svg class="filter-icon-btn" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
                <path d="M3 4.5h18M6 9h12M10 13.5h4" stroke-linecap="round"/>
                <circle cx="18" cy="16" r="2.5" stroke="currentColor"/>
                <circle cx="6" cy="16" r="2.5" stroke="currentColor"/>
              </svg>
              <span class="filter-badge" v-if="hasActiveFilters">{{ activeFiltersCount }}</span>
            </button>
            
            <div v-if="filterMenuOpen" class="filter-dropdown-menu glass-dropdown">
              <div class="filter-menu-header">
                <span>{{ $t('dashboard.filters') }}</span>
                <button v-if="hasActiveFilters" @click="clearFilters" class="clear-filter-btn">{{ $t('dashboard.clearFilters') }}</button>
              </div>
              
              <div class="filter-group">
                <label>{{ $t('dashboard.priority') }}</label>
                <div class="filter-options">
                  <button @click="filterPriority = 'all'" :class="['filter-option', filterPriority === 'all' && 'active']">{{ $t('dashboard.all') }}</button>
                  <button @click="filterPriority = 'high'" :class="['filter-option high', filterPriority === 'high' && 'active']">
                    <span class="dot red"></span> {{ $t('dashboard.high') }}
                  </button>
                  <button @click="filterPriority = 'medium'" :class="['filter-option medium', filterPriority === 'medium' && 'active']">
                    <span class="dot yellow"></span> {{ $t('dashboard.medium') }}
                  </button>
                  <button @click="filterPriority = 'low'" :class="['filter-option low', filterPriority === 'low' && 'active']">
                    <span class="dot green"></span> {{ $t('dashboard.low') }}
                  </button>
                </div>
              </div>
              
              <div class="filter-group">
                <label>{{ $t('dashboard.status') }}</label>
                <div class="filter-options">
                  <button @click="filterStatus = 'all'" :class="['filter-option', filterStatus === 'all' && 'active']">{{ $t('dashboard.all') }}</button>
                  <button @click="filterStatus = 'pending'" :class="['filter-option', filterStatus === 'pending' && 'active']">{{ $t('dashboard.pending') }}</button>
                  <button @click="filterStatus = 'completed'" :class="['filter-option', filterStatus === 'completed' && 'active']">{{ $t('dashboard.completed') }}</button>
                </div>
              </div>
              
              <div class="filter-result-info" v-if="hasActiveFilters">
                {{ $t('dashboard.showing') }} {{ filteredTasks.length }} {{ $t('dashboard.tasksOf') }} {{ stats.totalTasks }}
              </div>
            </div>
          </div>
          <router-link to="/tasks" class="view-all">{{ $t('dashboard.viewAll') }} →</router-link>
        </div>
      </div>
      
      <div class="tasks-card glass-card">
        <div v-if="filteredTasks.length === 0" class="empty-state">
          <div class="empty-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
              <rect x="3" y="3" width="18" height="18" rx="2" />
              <path d="M9 9h6M9 13h6M9 17h4" stroke-linecap="round"/>
            </svg>
          </div>
          <p>{{ $t('dashboard.noTasks') }}</p>
        </div>
        
        <div v-for="task in filteredTasks.slice(0, 6)" :key="task.id" class="task-item">
          <div class="task-check">
            <input type="checkbox" :checked="task.completed" @change="toggleTask(task.id, !task.completed)">
          </div>
          <div class="task-info">
            <div :class="['task-name', task.completed && 'completed']">{{ task.title }}</div>
            <div class="task-meta">
              <span :class="['priority-badge', task.priority]">
                {{ task.priority === 'high' ? $t('dashboard.high') : task.priority === 'medium' ? $t('dashboard.medium') : $t('dashboard.low') }}
              </span>
              <span class="task-date">{{ formatDate(task.created_at) }}</span>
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

    <div v-if="message" :class="['toast', messageType]">
      {{ message }}
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import { useI18n } from 'vue-i18n'
import Charts from '../components/Charts.vue'

const { t } = useI18n()
const authStore = useAuthStore()
const allTasks = ref([])

const filterPriority = ref('all')
const filterStatus = ref('all')
const filterMenuOpen = ref(false)
const message = ref('')
const messageType = ref('success')

const activeFiltersCount = computed(() => {
  let count = 0
  if (filterPriority.value !== 'all') count++
  if (filterStatus.value !== 'all') count++
  return count
})

const hasActiveFilters = computed(() => activeFiltersCount.value > 0)

const stats = ref({
  totalTasks: 0,
  completedTasks: 0,
  pendingTasks: 0,
  completionRate: 0,
  highPriority: 0,
  mediumPriority: 0,
  lowPriority: 0,
  highPercent: 0,
  mediumPercent: 0,
  lowPercent: 0,
  avgCompletionTime: 2.5,
  productivityScore: 85,
  streak: 7
})

const filteredTasks = computed(() => {
  let result = [...allTasks.value]
  if (filterPriority.value !== 'all') {
    result = result.filter(task => task.priority === filterPriority.value)
  }
  if (filterStatus.value === 'pending') {
    result = result.filter(task => !task.completed)
  } else if (filterStatus.value === 'completed') {
    result = result.filter(task => task.completed)
  }
  return result
})

const toggleFilterMenu = () => {
  filterMenuOpen.value = !filterMenuOpen.value
}

const clearFilters = () => {
  filterPriority.value = 'all'
  filterStatus.value = 'all'
  filterMenuOpen.value = false
}

const handleClickOutside = (event) => {
  if (!event.target.closest('.filter-dropdown-container') && filterMenuOpen.value) {
    filterMenuOpen.value = false
  }
}

const formatDate = (date) => {
  if (!date) return ''
  return new Date(date).toLocaleDateString()
}

const loadTasks = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/tasks/', {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    allTasks.value = response.data
    const completed = allTasks.value.filter(t => t.completed)
    const high = allTasks.value.filter(t => t.priority === 'high')
    const medium = allTasks.value.filter(t => t.priority === 'medium')
    const low = allTasks.value.filter(t => t.priority === 'low')
    
    stats.value.totalTasks = allTasks.value.length
    stats.value.completedTasks = completed.length
    stats.value.pendingTasks = allTasks.value.length - completed.length
    stats.value.completionRate = allTasks.value.length ? Math.round((completed.length / allTasks.value.length) * 100) : 0
    stats.value.highPriority = high.length
    stats.value.mediumPriority = medium.length
    stats.value.lowPriority = low.length
    stats.value.highPercent = allTasks.value.length ? (high.length / allTasks.value.length) * 100 : 0
    stats.value.mediumPercent = allTasks.value.length ? (medium.length / allTasks.value.length) * 100 : 0
    stats.value.lowPercent = allTasks.value.length ? (low.length / allTasks.value.length) * 100 : 0
  } catch (error) { console.error(error) }
}

const toggleTask = async (taskId, completed) => {
  try {
    await axios.put(`http://127.0.0.1:8000/tasks/${taskId}`, { completed }, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadTasks()
  } catch (error) { console.error(error) }
}

const deleteTask = async (taskId) => {
  if (confirm(t('tasks.deleteConfirm'))) {
    try {
      await axios.delete(`http://127.0.0.1:8000/tasks/${taskId}`, {
        headers: { Authorization: `Bearer ${authStore.token}` }
      })
      await loadTasks()
    } catch (error) { console.error(error) }
  }
}

onMounted(() => {
  loadTasks()
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>

<style scoped>
.dashboard-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 4px;
  display: flex;
  flex-direction: column;
  gap: 28px;
}

.animated-icon {
  display: inline-flex;
  animation: iconFloat 3s ease-in-out infinite;
}

.animated-icon svg {
  width: 20px;
  height: 20px;
}

.animated-icon.title-icon svg {
  width: 22px;
  height: 22px;
}

.animated-icon.small svg {
  width: 16px;
  height: 16px;
}

.animated-icon.tip-icon svg,
.animated-icon.motivation-icon svg {
  width: 28px;
  height: 28px;
}

@keyframes iconFloat {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-3px); }
}

.section-title {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 16px;
}

.section-title h2 {
  font-size: 18px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 16px 20px;
  transition: all 0.3s;
}

.stat-card:hover {
  transform: translateY(-3px);
}

.stat-icon {
  width: 44px;
  height: 44px;
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  animation: iconFloat 3s ease-in-out infinite;
}

.stat-icon svg {
  width: 20px;
  height: 20px;
}

.stat-icon.blue {
  background: rgba(59, 130, 246, 0.1);
  color: #3b82f6;
}

.stat-icon.green {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
}

.stat-icon.orange {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
}

.stat-icon.purple {
  background: rgba(139, 92, 246, 0.1);
  color: #8b5cf6;
}

.stat-value {
  font-size: 26px;
  font-weight: 800;
  color: var(--text-primary);
}

.stat-label {
  font-size: 12px;
  color: var(--text-secondary);
}

/* Filter Styles */
.filter-dropdown-container {
  position: relative;
}

.filter-trigger-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 16px;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  border-radius: 40px;
  cursor: pointer;
  transition: all 0.2s;
  position: relative;
}

.filter-trigger-btn:hover {
  background: #e2e8f0;
  transform: translateY(-2px);
}

.filter-trigger-btn.active {
  background: #3b82f6;
  border-color: #3b82f6;
  color: white;
}

.filter-icon-btn {
  width: 18px;
  height: 18px;
  color: #64748b;
}

.filter-trigger-btn.active .filter-icon-btn {
  color: white;
}

.filter-badge {
  position: absolute;
  top: -6px;
  right: -6px;
  background: #ef4444;
  color: white;
  font-size: 10px;
  padding: 2px 6px;
  border-radius: 10px;
  min-width: 18px;
  text-align: center;
}

.filter-dropdown-menu {
  position: absolute;
  top: 100%;
  right: 0;
  margin-top: 10px;
  width: 280px;
  background: white;
  border-radius: 20px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  border: 1px solid #e2e8f0;
  padding: 16px;
  z-index: 100;
}

.filter-menu-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
  padding-bottom: 8px;
  border-bottom: 1px solid #e2e8f0;
  font-weight: 600;
  color: var(--text-primary);
}

.clear-filter-btn {
  background: none;
  border: none;
  color: #ef4444;
  font-size: 12px;
  cursor: pointer;
}

.filter-group {
  margin-bottom: 16px;
}

.filter-group label {
  font-size: 12px;
  color: var(--text-secondary);
  margin-bottom: 8px;
  display: block;
  font-weight: 500;
}

.filter-options {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.filter-option {
  padding: 6px 14px;
  border-radius: 30px;
  font-size: 12px;
  background: #f1f5f9;
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s;
}

.filter-option:hover {
  transform: scale(1.02);
  background: #e2e8f0;
}

.filter-option.active {
  background: #3b82f6;
  color: white;
}

.filter-option.high.active { background: #ef4444; }
.filter-option.medium.active { background: #f59e0b; }
.filter-option.low.active { background: #10b981; }

.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}
.dot.red { background: #ef4444; }
.dot.yellow { background: #f59e0b; }
.dot.green { background: #10b981; }

.filter-result-info {
  margin-top: 12px;
  padding-top: 8px;
  border-top: 1px solid #e2e8f0;
  font-size: 12px;
  color: var(--text-secondary);
  text-align: center;
}

.view-all {
  font-size: 13px;
  color: #3b82f6;
  text-decoration: none;
  transition: all 0.2s;
}

.view-all:hover {
  transform: translateX(-3px);
}

.tasks-card {
  padding: 20px;
}

.task-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 0;
  border-bottom: 1px solid var(--border-color);
  transition: all 0.2s;
}

.task-item:hover {
  background: #f8fafc;
  margin: 0 -8px;
  padding: 12px 8px;
  border-radius: 12px;
}

.task-check input {
  width: 18px;
  height: 18px;
  cursor: pointer;
  accent-color: #3b82f6;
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

.task-meta {
  display: flex;
  gap: 10px;
  align-items: center;
}

.priority-badge {
  font-size: 10px;
  padding: 2px 10px;
  border-radius: 20px;
}

.priority-badge.high { background: #fee2e2; color: #dc2626; }
.priority-badge.medium { background: #fed7aa; color: #ea580c; }
.priority-badge.low { background: #d1fae5; color: #059669; }

.task-date {
  font-size: 10px;
  color: var(--text-secondary);
}

.task-delete {
  background: none;
  border: none;
  cursor: pointer;
  color: #94a3b8;
  padding: 6px;
  border-radius: 8px;
  transition: all 0.2s;
}

.task-delete:hover {
  color: #ef4444;
  background: #fee2e2;
  transform: scale(1.05);
}

.task-delete svg {
  width: 18px;
  height: 18px;
}

.empty-state {
  text-align: center;
  padding: 40px;
}

.empty-icon svg {
  width: 48px;
  height: 48px;
  margin: 0 auto 12px;
  color: #94a3b8;
}

.empty-state p {
  color: var(--text-secondary);
}

.toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  padding: 10px 20px;
  border-radius: 40px;
  font-size: 13px;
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

@media (max-width: 1024px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
@media (max-width: 640px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
  .filter-dropdown-menu {
    position: fixed;
    top: auto;
    right: 16px;
    left: 16px;
    width: auto;
  }
  .header-actions {
    gap: 12px;
  }
  .filter-trigger-btn {
    padding: 6px 14px;
  }
}
</style>