import { defineStore } from 'pinia'
import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('access_token'),
    user: null
  }),

  getters: {
    isAuthenticated: (state) => !!state.token
  },

  actions: {
    async register(userData) {
      try {
        const response = await axios.post(`${API_URL}/auth/register`, userData)
        return { success: true, data: response.data }
      } catch (error) {
        return { success: false, error: error.response?.data?.detail || 'خطا در ثبت‌نام' }
      }
    },

    async login(credentials) {
      try {
        const response = await axios.post(`${API_URL}/auth/login`, credentials)
        this.token = response.data.access_token
        localStorage.setItem('access_token', this.token)
        await this.fetchProfile()
        return { success: true }
      } catch (error) {
        return { success: false, error: error.response?.data?.detail || 'خطا در ورود' }
      }
    },

    async fetchProfile() {
      if (!this.token) return
      try {
        const response = await axios.get(`${API_URL}/auth/profile`, {
          headers: { Authorization: `Bearer ${this.token}` }
        })
        this.user = response.data
      } catch (error) {
        this.logout()
      }
    },

    logout() {
      this.token = null
      this.user = null
      localStorage.removeItem('access_token')
    }
  }
})