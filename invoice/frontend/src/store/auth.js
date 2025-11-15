import { defineStore } from 'pinia'
import authService from '../services/authService'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    user: authService.getCurrentUser(),
    isAuthenticated: authService.isAuthenticated(),
    loading: false
  }),

  getters: {
    currentUser: (state) => state.user,
    isLoggedIn: (state) => state.isAuthenticated,
    isLoading: (state) => state.loading
  },

  actions: {
    async login(username, password) {
      this.loading = true
      try {
        const response = await authService.login(username, password)
        this.user = {
          username: response.username,
          email: response.email,
          role: response.role
        }
        this.isAuthenticated = true
        return response
      } catch (error) {
        this.isAuthenticated = false
        this.user = null
        throw error
      } finally {
        this.loading = false
      }
    },

    async refreshToken() {
      try {
        const response = await authService.refreshToken()
        this.user = {
          username: response.username,
          email: response.email,
          role: response.role
        }
        this.isAuthenticated = true
        return response
      } catch (error) {
        this.logout()
        throw error
      }
    },

    logout() {
      authService.logout()
      this.user = null
      this.isAuthenticated = false
    },

    checkAuth() {
      this.isAuthenticated = authService.isAuthenticated()
      this.user = authService.getCurrentUser()
      
      if (!this.isAuthenticated) {
        this.user = null
      }
    }
  }
})