<template>
  <div class="charts-container">
    <div class="charts-grid">
      <!-- نمودار خطی - روند تسک‌ها -->
      <div class="chart-card glass-card">
        <div class="chart-header">
          <div class="chart-icon trend-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <path d="M2 20L22 20" stroke-linecap="round"/>
              <path d="M4 16L8 8L12 12L20 4" stroke-linecap="round"/>
              <circle cx="4" cy="16" r="1.5" fill="currentColor" stroke="none"/>
              <circle cx="8" cy="8" r="1.5" fill="currentColor" stroke="none"/>
              <circle cx="12" cy="12" r="1.5" fill="currentColor" stroke="none"/>
              <circle cx="20" cy="4" r="1.5" fill="currentColor" stroke="none"/>
            </svg>
          </div>
          <h3 class="chart-title">{{ $t('charts.trendTitle') }}</h3>
        </div>
        <canvas ref="trendChart"></canvas>
      </div>

      <!-- نمودار دایره‌ای - توزیع اولویت‌ها -->
      <div class="chart-card glass-card">
        <div class="chart-header">
          <div class="chart-icon doughnut-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="12" cy="12" r="10" stroke-linecap="round"/>
              <path d="M12 2a10 10 0 0 1 8.66 5" stroke-linecap="round"/>
              <path d="M12 22a10 10 0 0 1-8.66-5" stroke-linecap="round"/>
              <circle cx="12" cy="12" r="3" fill="currentColor" stroke="none"/>
            </svg>
          </div>
          <h3 class="chart-title">{{ $t('charts.priorityTitle') }}</h3>
        </div>
        <canvas ref="priorityChart"></canvas>
      </div>

      <!-- نمودار میله‌ای - تسک‌های روزهای اخیر -->
      <div class="chart-card glass-card">
        <div class="chart-header">
          <div class="chart-icon bar-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <rect x="3" y="3" width="4" height="18" rx="1" stroke-linecap="round"/>
              <rect x="10" y="8" width="4" height="13" rx="1" stroke-linecap="round"/>
              <rect x="17" y="12" width="4" height="9" rx="1" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="chart-title">{{ $t('charts.activityTitle') }}</h3>
        </div>
        <canvas ref="activityChart"></canvas>
      </div>

      <!-- نمودار پیشرفت - نرخ تکمیل -->
      <div class="chart-card glass-card">
        <div class="chart-header">
          <div class="chart-icon target-icon">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
              <circle cx="12" cy="12" r="10" stroke-linecap="round"/>
              <circle cx="12" cy="12" r="6" stroke-linecap="round"/>
              <circle cx="12" cy="12" r="2" fill="currentColor" stroke="none"/>
              <path d="M12 2v4M12 18v4M2 12h4M18 12h4" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="chart-title">{{ $t('charts.completionTitle') }}</h3>
        </div>
        <canvas ref="completionChart"></canvas>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import Chart from 'chart.js/auto'
import { useI18n } from 'vue-i18n'

const { t } = useI18n()

const props = defineProps({
  tasks: {
    type: Array,
    default: () => []
  },
  stats: {
    type: Object,
    default: () => ({})
  }
})

const trendChart = ref(null)
const priorityChart = ref(null)
const activityChart = ref(null)
const completionChart = ref(null)

let trendInstance = null
let priorityInstance = null
let activityInstance = null
let completionInstance = null

const getLast7DaysData = () => {
  const days = []
  const completedData = []
  const createdData = []
  
  const weekDays = [
    t('charts.saturday'),
    t('charts.sunday'),
    t('charts.monday'),
    t('charts.tuesday'),
    t('charts.wednesday'),
    t('charts.thursday'),
    t('charts.friday')
  ]
  
  for (let i = 6; i >= 0; i--) {
    const date = new Date()
    date.setDate(date.getDate() - i)
    const dayIndex = date.getDay()
    const dayName = weekDays[6 - dayIndex] || weekDays[i % 7]
    days.push(dayName)
    
    const dateStr = date.toDateString()
    const completed = props.tasks.filter(t => {
      const taskDate = new Date(t.created_at).toDateString()
      return taskDate === dateStr && t.completed
    }).length
    
    const created = props.tasks.filter(t => {
      const taskDate = new Date(t.created_at).toDateString()
      return taskDate === dateStr
    }).length
    
    completedData.push(completed)
    createdData.push(created)
  }
  
  return { days, completedData, createdData }
}

const getPriorityData = () => {
  const high = props.tasks.filter(t => t.priority === 'high').length
  const medium = props.tasks.filter(t => t.priority === 'medium').length
  const low = props.tasks.filter(t => t.priority === 'low').length
  return { high, medium, low }
}

const createTrendChart = () => {
  if (trendInstance) trendInstance.destroy()
  
  const { days, completedData, createdData } = getLast7DaysData()
  
  trendInstance = new Chart(trendChart.value, {
    type: 'line',
    data: {
      labels: days,
      datasets: [
        {
          label: t('charts.completedTasks'),
          data: completedData,
          borderColor: '#10b981',
          backgroundColor: 'rgba(16, 185, 129, 0.1)',
          tension: 0.4,
          fill: true
        },
        {
          label: t('charts.createdTasks'),
          data: createdData,
          borderColor: '#3b82f6',
          backgroundColor: 'rgba(59, 130, 246, 0.1)',
          tension: 0.4,
          fill: true
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: true,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { font: { family: 'Vazirmatn' } }
        }
      }
    }
  })
}

const createPriorityChart = () => {
  if (priorityInstance) priorityInstance.destroy()
  
  const { high, medium, low } = getPriorityData()
  
  priorityInstance = new Chart(priorityChart.value, {
    type: 'doughnut',
    data: {
      labels: [t('charts.highPriority'), t('charts.mediumPriority'), t('charts.lowPriority')],
      datasets: [{
        data: [high, medium, low],
        backgroundColor: ['#ef4444', '#f59e0b', '#10b981'],
        borderWidth: 0
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { font: { family: 'Vazirmatn' } }
        }
      }
    }
  })
}

const createActivityChart = () => {
  if (activityInstance) activityInstance.destroy()
  
  const { days, completedData } = getLast7DaysData()
  
  activityInstance = new Chart(activityChart.value, {
    type: 'bar',
    data: {
      labels: days,
      datasets: [{
        label: t('charts.completedTasks'),
        data: completedData,
        backgroundColor: '#3b82f6',
        borderRadius: 8
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { font: { family: 'Vazirmatn' } }
        }
      }
    }
  })
}

const createCompletionChart = () => {
  if (completionInstance) completionInstance.destroy()
  
  const completed = props.stats.completedTasks || 0
  const pending = props.stats.pendingTasks || 0
  
  completionInstance = new Chart(completionChart.value, {
    type: 'doughnut',
    data: {
      labels: [t('charts.completed'), t('charts.pending')],
      datasets: [{
        data: [completed, pending],
        backgroundColor: ['#10b981', '#94a3b8'],
        borderWidth: 0
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: 'bottom',
          labels: { font: { family: 'Vazirmatn' } }
        }
      }
    }
  })
}

const updateCharts = () => {
  if (props.tasks.length > 0) {
    createTrendChart()
    createPriorityChart()
    createActivityChart()
    createCompletionChart()
  }
}

watch(() => props.tasks, () => {
  updateCharts()
}, { deep: true })

watch(() => t('charts.trendTitle'), () => {
  updateCharts()
})

onMounted(() => {
  updateCharts()
})
</script>

<style scoped>
.charts-container {
  width: 100%;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 24px;
}

.chart-card {
  padding: 20px;
  transition: all 0.3s;
}

.chart-card:hover {
  transform: translateY(-4px);
}

.chart-header {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-bottom: 16px;
}

.chart-icon {
  width: 28px;
  height: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: var(--primary);
}

.chart-icon svg {
  width: 24px;
  height: 24px;
}

.trend-icon {
  color: #3b82f6;
}

.doughnut-icon {
  color: #8b5cf6;
}

.bar-icon {
  color: #10b981;
}

.target-icon {
  color: #f59e0b;
}

.chart-title {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-primary);
  margin: 0;
  text-align: center;
}

canvas {
  max-height: 280px;
  width: 100% !important;
}

@media (max-width: 768px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
  
  .chart-card {
    padding: 16px;
  }
  
  .chart-icon {
    width: 24px;
    height: 24px;
  }
  
  .chart-icon svg {
    width: 20px;
    height: 20px;
  }
  
  .chart-title {
    font-size: 14px;
  }
}
</style>