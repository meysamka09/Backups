<template>
  <div class="team-chat glass-card">
    <div class="chat-header">
      <h3>💬 چت تیم</h3>
      <div class="chat-status">
        <span class="status-dot" :class="{ online: isConnected }"></span>
        <span>{{ isConnected ? 'متصل' : 'در حال اتصال...' }}</span>
      </div>
    </div>
    
    <div class="chat-messages" ref="messagesContainer">
      <div v-if="messages.length === 0" class="empty-chat">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
          <path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z" />
        </svg>
        <p>هنوز پیامی وجود ندارد</p>
        <p class="empty-hint">اولین پیام را ارسال کنید</p>
      </div>
      
      <div v-for="msg in messages" :key="msg.id" class="message-item" :class="{ own: msg.user_id === currentUserId }">
        <div class="message-avatar">
          <span>{{ msg.username?.charAt(0)?.toUpperCase() || 'U' }}</span>
        </div>
        <div class="message-bubble">
          <div class="message-header">
            <span class="message-author">{{ msg.username }}</span>
            <span class="message-time">{{ msg.created_at }}</span>
          </div>
          <div class="message-text">{{ msg.message }}</div>
        </div>
      </div>
    </div>
    
    <form @submit.prevent="sendMessage" class="chat-input-form">
      <input
        v-model="newMessage"
        type="text"
        placeholder="پیام خود را بنویسید..."
        class="chat-input"
        :disabled="!isConnected"
      />
      <button type="submit" :disabled="!isConnected || !newMessage.trim()" class="send-btn">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor">
          <path d="M22 2L11 13M22 2l-7 20-4-9-9-4 20-7z" />
        </svg>
      </button>
    </form>
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch, nextTick } from 'vue'
import { useAuthStore } from '../stores/auth'

const props = defineProps({
  teamId: {
    type: Number,
    required: true
  }
})

const authStore = useAuthStore()
const messages = ref([])
const newMessage = ref('')
const isConnected = ref(false)
const messagesContainer = ref(null)
let ws = null

const currentUserId = authStore.user?.id

const scrollToBottom = () => {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

const loadMessages = async () => {
  try {
    const response = await fetch(`http://127.0.0.1:8000/chat/messages/${props.teamId}`, {
      headers: {
        'Authorization': `Bearer ${authStore.token}`
      }
    })
    if (response.ok) {
      const data = await response.json()
      messages.value = data
      scrollToBottom()
    }
  } catch (error) {
    console.error('Error loading messages:', error)
  }
}

const connectWebSocket = () => {
  const token = authStore.token
  const wsUrl = `ws://127.0.0.1:8000/chat/ws/${props.teamId}?token=${token}`
  
  ws = new WebSocket(wsUrl)
  
  ws.onopen = () => {
    isConnected.value = true
    console.log('WebSocket connected')
  }
  
  ws.onmessage = (event) => {
    const data = JSON.parse(event.data)
    if (data.type === 'message') {
      messages.value.push(data)
      scrollToBottom()
    }
  }
  
  ws.onerror = (error) => {
    console.error('WebSocket error:', error)
    isConnected.value = false
  }
  
  ws.onclose = () => {
    console.log('WebSocket disconnected')
    isConnected.value = false
    setTimeout(() => {
      if (props.teamId) {
        connectWebSocket()
      }
    }, 3000)
  }
}

const sendMessage = () => {
  if (!newMessage.value.trim() || !isConnected.value) return
  
  ws.send(newMessage.value)
  newMessage.value = ''
}

watch(() => props.teamId, (newVal) => {
  if (ws) {
    ws.close()
  }
  if (newVal) {
    loadMessages()
    connectWebSocket()
  }
})

onMounted(() => {
  if (props.teamId) {
    loadMessages()
    connectWebSocket()
  }
})

onUnmounted(() => {
  if (ws) {
    ws.close()
  }
})
</script>

<style scoped>
.team-chat {
  display: flex;
  flex-direction: column;
  height: 350px;
  margin-top: 16px;
  background: var(--glass-bg);
  border-radius: 16px;
  overflow: hidden;
}

.chat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border-color);
  background: var(--bg-surface);
}

.chat-header h3 {
  font-size: 14px;
  font-weight: 600;
  margin: 0;
}

.chat-status {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  color: var(--text-secondary);
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #ef4444;
}

.status-dot.online {
  background: #10b981;
  animation: pulse 1.5s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.5; }
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: var(--glass-bg);
}

.empty-chat {
  text-align: center;
  padding: 40px 20px;
  color: var(--text-secondary);
}

.empty-chat svg {
  width: 48px;
  height: 48px;
  margin: 0 auto 12px;
  color: var(--text-secondary);
}

.empty-hint {
  font-size: 12px;
  margin-top: 8px;
  opacity: 0.7;
}

.message-item {
  display: flex;
  gap: 10px;
  max-width: 80%;
}

.message-item.own {
  align-self: flex-end;
  flex-direction: row-reverse;
}

.message-avatar {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, var(--primary), var(--primary-dark));
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-weight: bold;
  font-size: 12px;
  flex-shrink: 0;
}

.message-bubble {
  background: var(--hover-bg);
  border-radius: 16px;
  padding: 8px 12px;
  max-width: calc(100% - 42px);
}

.message-item.own .message-bubble {
  background: var(--primary);
  color: white;
}

.message-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 4px;
  font-size: 11px;
}

.message-author {
  font-weight: 600;
  color: var(--text-primary);
}

.message-item.own .message-author {
  color: white;
}

.message-time {
  font-size: 10px;
  color: var(--text-secondary);
}

.message-item.own .message-time {
  color: rgba(255, 255, 255, 0.7);
}

.message-text {
  font-size: 13px;
  word-break: break-word;
}

.chat-input-form {
  display: flex;
  gap: 8px;
  padding: 12px 16px;
  border-top: 1px solid var(--border-color);
  background: var(--bg-surface);
}

.chat-input {
  flex: 1;
  padding: 10px 14px;
  border: 1px solid var(--border-color);
  border-radius: 24px;
  background: var(--input-bg);
  color: var(--text-primary);
  font-size: 13px;
}

.chat-input:focus {
  outline: none;
  border-color: var(--primary);
}

.send-btn {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: var(--primary);
  border: none;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
}

.send-btn svg {
  width: 18px;
  height: 18px;
  color: white;
}

.send-btn:hover:not(:disabled) {
  background: var(--primary-dark);
  transform: scale(1.05);
}

.send-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
