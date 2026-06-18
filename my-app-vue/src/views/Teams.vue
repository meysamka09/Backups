<template>
  <div class="teams-page">
    <div class="page-header">
      <h1>👥 مدیریت تیم‌ها</h1>
      <p>تیم‌های خود را مدیریت کنید و با دیگران همکاری کنید</p>
      <button @click="showCreateModal = true" class="btn-primary">
        <svg class="plus-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
          <path d="M12 4v16m8-8H4" stroke-linecap="round"/>
        </svg>
        ایجاد تیم جدید
      </button>
    </div>

    <!-- لیست تیم‌ها -->
    <div v-if="teams.length === 0" class="empty-teams glass-card">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
        <path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2" />
        <circle cx="9" cy="7" r="4" />
        <path d="M23 21v-2a4 4 0 00-3-3.87" />
        <path d="M16 3.13a4 4 0 010 7.75" />
      </svg>
      <h3>هنوز هیچ تیمی ندارید</h3>
      <p>یک تیم جدید ایجاد کنید و همکاری را شروع کنید</p>
      <button @click="showCreateModal = true" class="btn-primary">ایجاد اولین تیم</button>
    </div>

    <div v-else class="teams-grid">
      <div v-for="team in teams" :key="team.id" class="team-card glass-card">
        <div class="team-card-header">
          <div class="team-info">
            <h4>{{ team.name }}</h4>
            <p>{{ team.description || 'بدون توضیحات' }}</p>
          </div>
          <div class="team-actions">
            <button @click="viewTeam(team)" class="icon-btn" title="مشاهده تیم">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z" />
                <circle cx="12" cy="12" r="3" />
              </svg>
            </button>
            <button v-if="team.owner_id === currentUserId" @click="deleteTeam(team.id)" class="icon-btn delete" title="حذف تیم">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
                <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
        <div class="team-card-footer">
          <div class="team-members">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2" />
              <circle cx="9" cy="7" r="4" />
            </svg>
            <span>{{ team.members_count || 0 }} عضو</span>
          </div>
          <div class="team-owner">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M12 2a10 10 0 1 0 10 10" />
              <path d="M12 6v6l4 2" />
            </svg>
            <span>مالک</span>
          </div>
        </div>
      </div>
    </div>

    <!-- مودال ایجاد تیم -->
    <div v-if="showCreateModal" class="modal-overlay" @click="showCreateModal = false">
      <div class="modal-container glass-card" @click.stop>
        <div class="modal-header">
          <h3>ایجاد تیم جدید</h3>
          <button @click="showCreateModal = false" class="close-modal">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="createTeam">
            <div class="form-group">
              <label>نام تیم *</label>
              <input v-model="newTeam.name" type="text" class="input-glass" required />
            </div>
            <div class="form-group">
              <label>توضیحات</label>
              <textarea v-model="newTeam.description" rows="3" class="input-glass"></textarea>
            </div>
            <div class="form-actions">
              <button type="submit" class="btn-primary">ایجاد تیم</button>
              <button type="button" @click="showCreateModal = false" class="btn-secondary">انصراف</button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- مودال جزئیات تیم (با چت) -->
    <div v-if="selectedTeam" class="modal-overlay" @click="closeTeamModal">
      <div class="modal-container team-details glass-card" @click.stop>
        <div class="modal-header">
          <h3>{{ selectedTeam.name }}</h3>
          <button @click="closeTeamModal" class="close-modal">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
        <div class="modal-body">
          <div class="team-description">
            <p>{{ selectedTeam.description || 'بدون توضیحات' }}</p>
          </div>

          <!-- اعضای تیم -->
          <div class="team-members-section">
            <div class="section-header">
              <h4>اعضای تیم ({{ members.length }})</h4>
              <button @click="openAddMemberModal" class="btn-sm btn-primary">
                <svg class="plus-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor">
                  <path d="M12 4v16m8-8H4" />
                </svg>
                افزودن عضو
              </button>
            </div>
            <div class="members-list">
              <div v-for="member in members" :key="member.id" class="member-item">
                <div class="member-avatar">
                  <span>{{ member.username?.charAt(0)?.toUpperCase() || 'U' }}</span>
                </div>
                <div class="member-info">
                  <div class="member-name">{{ member.username }}</div>
                  <div class="member-email">{{ member.email }}</div>
                  <div class="member-role">
                    <span :class="['role-badge', member.role]">
                      {{ member.role === 'owner' ? 'مالک' : member.role === 'admin' ? 'مدیر' : 'عضو' }}
                    </span>
                  </div>
                </div>
                <div class="member-actions">
                  <button v-if="canRemoveMember(member)" @click="removeMember(member.user_id)" class="icon-btn delete">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
                      <path d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- تسک‌های تیم -->
          <div class="team-tasks-section">
            <div class="section-header">
              <h4>تسک‌های تیم</h4>
              <router-link :to="`/tasks?team=${selectedTeam.id}`" class="btn-sm btn-secondary">
                مشاهده همه
              </router-link>
            </div>
            <div class="tasks-list">
              <div v-for="task in teamTasks" :key="task.id" class="task-item-mini">
                <div :class="['task-priority-dot', task.priority]"></div>
                <div class="task-title">{{ task.title }}</div>
                <div class="task-status">
                  <span v-if="task.completed" class="completed-badge">✓ انجام شده</span>
                  <span v-else class="pending-badge">⏳ در انتظار</span>
                </div>
              </div>
              <div v-if="teamTasks.length === 0" class="no-tasks">
                <p>هیچ تسکی در این تیم وجود ندارد</p>
              </div>
            </div>
          </div>

          <!-- چت تیم (جدید) -->
          <div class="team-chat-section">
            <div class="section-header">
              <h4>💬 چت تیم</h4>
            </div>
            <TeamChat :teamId="selectedTeam.id" />
          </div>
        </div>
      </div>
    </div>

    <!-- مودال افزودن عضو با جستجو -->
    <div v-if="showAddMemberModal" class="modal-overlay" @click="showAddMemberModal = false">
      <div class="modal-container glass-card" @click.stop>
        <div class="modal-header">
          <h3>افزودن عضو جدید</h3>
          <button @click="showAddMemberModal = false" class="close-modal">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
              <path d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label>جستجوی کاربر</label>
            <input 
              v-model="userSearch" 
              type="text" 
              class="input-glass" 
              placeholder="نام کاربری یا ایمیل..."
              @input="searchUsers"
            />
          </div>
          
          <div v-if="searchResults.length > 0" class="search-results">
            <div 
              v-for="user in searchResults" 
              :key="user.id" 
              class="search-result-item"
              @click="selectUser(user)"
            >
              <div class="result-avatar">
                <span>{{ user.username?.charAt(0)?.toUpperCase() || 'U' }}</span>
              </div>
              <div class="result-info">
                <div class="result-name">{{ user.username }}</div>
                <div class="result-email">{{ user.email }}</div>
                <div class="result-id">ID: {{ user.id }}</div>
              </div>
            </div>
          </div>

          <div v-if="selectedUser" class="selected-user">
            <div class="selected-user-info">
              <span>کاربر انتخاب شده:</span>
              <strong>{{ selectedUser.username }}</strong> (ID: {{ selectedUser.id }})
            </div>
            <button @click="clearSelectedUser" class="clear-btn">تغییر</button>
          </div>

          <div class="form-group" v-if="selectedUser">
            <label>نقش</label>
            <select v-model="memberRole" class="select-glass">
              <option value="member">عضو</option>
              <option value="admin">مدیر</option>
            </select>
          </div>

          <div class="form-actions">
            <button 
              type="submit" 
              @click="addMember" 
              :disabled="!selectedUser" 
              class="btn-primary"
            >
              افزودن عضو
            </button>
            <button type="button" @click="showAddMemberModal = false" class="btn-secondary">انصراف</button>
          </div>
          
          <div v-if="memberError" class="error-message">{{ memberError }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'
import TeamChat from '../components/TeamChat.vue'

const authStore = useAuthStore()
const teams = ref([])
const members = ref([])
const teamTasks = ref([])
const selectedTeam = ref(null)
const showCreateModal = ref(false)
const showAddMemberModal = ref(false)
const memberRole = ref('member')
const memberError = ref('')
const userSearch = ref('')
const searchResults = ref([])
const selectedUser = ref(null)

const newTeam = ref({
  name: '',
  description: ''
})

const currentUserId = computed(() => authStore.user?.id)

const searchUsers = async () => {
  if (userSearch.value.length < 2) {
    searchResults.value = []
    return
  }
  
  try {
    const response = await axios.get(`http://127.0.0.1:8000/users/?search=${userSearch.value}`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    searchResults.value = response.data.filter(u => u.id !== currentUserId.value)
  } catch (error) {
    console.error(error)
  }
}

const selectUser = (user) => {
  selectedUser.value = user
  userSearch.value = ''
  searchResults.value = []
}

const clearSelectedUser = () => {
  selectedUser.value = null
}

const openAddMemberModal = () => {
  selectedUser.value = null
  userSearch.value = ''
  searchResults.value = []
  memberRole.value = 'member'
  memberError.value = ''
  showAddMemberModal.value = true
}

const loadTeams = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/teams/', {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    teams.value = response.data
  } catch (error) {
    console.error(error)
  }
}

const createTeam = async () => {
  try {
    const response = await axios.post('http://127.0.0.1:8000/teams/', newTeam.value, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    teams.value.unshift(response.data)
    showCreateModal.value = false
    newTeam.value = { name: '', description: '' }
  } catch (error) {
    console.error(error)
  }
}

const deleteTeam = async (teamId) => {
  if (!confirm('آیا از حذف این تیم مطمئن هستید؟')) return
  try {
    await axios.delete(`http://127.0.0.1:8000/teams/${teamId}`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadTeams()
  } catch (error) {
    console.error(error)
  }
}

const viewTeam = async (team) => {
  selectedTeam.value = team
  await loadMembers(team.id)
  await loadTeamTasks(team.id)
}

const loadMembers = async (teamId) => {
  try {
    const response = await axios.get(`http://127.0.0.1:8000/teams/${teamId}/members`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    members.value = response.data
  } catch (error) {
    console.error(error)
  }
}

const loadTeamTasks = async (teamId) => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/tasks/', {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    teamTasks.value = response.data.filter(t => t.team_id === teamId).slice(0, 5)
  } catch (error) {
    console.error(error)
  }
}

const addMember = async () => {
  memberError.value = ''
  
  if (!selectedUser.value) {
    memberError.value = 'لطفاً یک کاربر را انتخاب کنید'
    return
  }
  
  try {
    await axios.post(`http://127.0.0.1:8000/teams/${selectedTeam.value.id}/members`, {
      user_id: selectedUser.value.id,
      role: memberRole.value
    }, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadMembers(selectedTeam.value.id)
    showAddMemberModal.value = false
    selectedUser.value = null
    memberRole.value = 'member'
  } catch (error) {
    console.error(error)
    memberError.value = error.response?.data?.detail || 'خطا در افزودن عضو'
  }
}

const removeMember = async (userId) => {
  if (!confirm('آیا از حذف این عضو مطمئن هستید؟')) return
  try {
    await axios.delete(`http://127.0.0.1:8000/teams/${selectedTeam.value.id}/members/${userId}`, {
      headers: { Authorization: `Bearer ${authStore.token}` }
    })
    await loadMembers(selectedTeam.value.id)
  } catch (error) {
    console.error(error)
  }
}

const canRemoveMember = (member) => {
  if (!selectedTeam.value) return false
  if (selectedTeam.value.owner_id === currentUserId.value) return true
  if (member.role === 'owner') return false
  const currentMember = members.value.find(m => m.user_id === currentUserId.value)
  return currentMember?.role === 'admin' && member.role !== 'admin'
}

const closeTeamModal = () => {
  selectedTeam.value = null
  members.value = []
  teamTasks.value = []
}

onMounted(() => {
  loadTeams()
})
</script>

<style scoped>
.teams-page {
  max-width: 1200px;
  margin: 0 auto;
}

.page-header {
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 8px;
}

.page-header p {
  color: var(--text-secondary);
  margin-bottom: 16px;
}

.plus-icon {
  width: 16px;
  height: 16px;
  margin-right: 6px;
}

.empty-teams {
  text-align: center;
  padding: 60px 20px;
}

.empty-teams svg {
  width: 80px;
  height: 80px;
  margin: 0 auto 20px;
  color: var(--text-secondary);
}

.empty-teams h3 {
  font-size: 18px;
  margin-bottom: 8px;
}

.empty-teams p {
  color: var(--text-secondary);
  margin-bottom: 20px;
}

.teams-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
}

.team-card {
  padding: 20px;
  transition: all 0.3s;
}

.team-card:hover {
  transform: translateY(-3px);
}

.team-card-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 16px;
}

.team-info h4 {
  font-size: 16px;
  font-weight: 600;
  margin: 0 0 6px 0;
}

.team-info p {
  font-size: 13px;
  color: var(--text-secondary);
  margin: 0;
}

.team-actions {
  display: flex;
  gap: 8px;
}

.icon-btn {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 6px;
  border-radius: 8px;
  transition: all 0.2s;
}

.icon-btn svg {
  width: 18px;
  height: 18px;
}

.icon-btn:hover {
  background: var(--hover-bg);
  color: var(--primary);
}

.icon-btn.delete:hover {
  color: #ef4444;
  background: #fee2e2;
}

.team-card-footer {
  display: flex;
  gap: 16px;
  padding-top: 12px;
  border-top: 1px solid var(--border-color);
}

.team-members, .team-owner {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  color: var(--text-secondary);
}

.team-members svg, .team-owner svg {
  width: 14px;
  height: 14px;
}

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
  max-width: 650px;
  max-height: 85vh;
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
  margin: 0;
}

.close-modal {
  background: none;
  border: none;
  cursor: pointer;
  color: var(--text-secondary);
  padding: 4px;
  border-radius: 8px;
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

.form-group {
  margin-bottom: 16px;
}

.form-group label {
  display: block;
  font-size: 13px;
  font-weight: 500;
  margin-bottom: 6px;
}

.form-actions {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}

.btn-sm {
  padding: 6px 12px;
  font-size: 12px;
}

.error-message {
  margin-top: 12px;
  padding: 10px;
  background: #fee2e2;
  border-radius: 8px;
  color: #dc2626;
  font-size: 13px;
  text-align: center;
}

.search-results {
  max-height: 200px;
  overflow-y: auto;
  border: 1px solid var(--border-color);
  border-radius: 12px;
  margin-bottom: 16px;
}

.search-result-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  cursor: pointer;
  transition: all 0.2s;
  border-bottom: 1px solid var(--border-color);
}

.search-result-item:last-child {
  border-bottom: none;
}

.search-result-item:hover {
  background: var(--hover-bg);
}

.result-avatar {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: bold;
}

.result-info {
  flex: 1;
}

.result-name {
  font-weight: 500;
  font-size: 14px;
}

.result-email {
  font-size: 11px;
  color: var(--text-secondary);
}

.result-id {
  font-size: 10px;
  color: var(--text-secondary);
}

.selected-user {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px;
  background: rgba(16, 185, 129, 0.1);
  border-radius: 12px;
  margin-bottom: 16px;
}

.selected-user-info {
  font-size: 13px;
}

.selected-user-info strong {
  color: var(--primary);
}

.clear-btn {
  background: none;
  border: none;
  color: #ef4444;
  cursor: pointer;
  font-size: 12px;
  padding: 4px 8px;
  border-radius: 8px;
}

.clear-btn:hover {
  background: #fee2e2;
}

.team-members-section, .team-tasks-section, .team-chat-section {
  margin-top: 24px;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.section-header h4 {
  font-size: 15px;
  font-weight: 600;
  margin: 0;
}

.members-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: 250px;
  overflow-y: auto;
}

.member-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  background: var(--hover-bg);
  border-radius: 12px;
}

.member-avatar {
  width: 36px;
  height: 36px;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: bold;
}

.member-info {
  flex: 1;
}

.member-name {
  font-weight: 500;
  font-size: 14px;
}

.member-email {
  font-size: 11px;
  color: var(--text-secondary);
}

.role-badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 10px;
  font-weight: 500;
}

.role-badge.owner {
  background: #fef3c7;
  color: #d97706;
}

.role-badge.admin {
  background: #dbeafe;
  color: #2563eb;
}

.role-badge.member {
  background: #e2e8f0;
  color: #475569;
}

.task-item-mini {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 0;
  border-bottom: 1px solid var(--border-color);
}

.task-priority-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.task-priority-dot.high { background: #ef4444; }
.task-priority-dot.medium { background: #f59e0b; }
.task-priority-dot.low { background: #10b981; }

.task-title {
  flex: 1;
  font-size: 13px;
}

.completed-badge, .pending-badge {
  font-size: 10px;
  padding: 2px 8px;
  border-radius: 12px;
}

.completed-badge {
  background: #d1fae5;
  color: #059669;
}

.pending-badge {
  background: #fef3c7;
  color: #d97706;
}

.no-tasks {
  text-align: center;
  padding: 20px;
  color: var(--text-secondary);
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
</style>
