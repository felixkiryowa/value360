import axios from 'axios'

const API_BASE_URL = 'http://localhost:8080/api/auth'

class AuthService {
  constructor() {
    this.refreshPromise = null
  }

  async login(username, password) {
    const response = await axios.post(`${API_BASE_URL}/login`, {
      username,
      password
    })
    
    if (response.data.token) {
      this.setTokens(response.data)
    }
    
    return response.data
  }

  async refreshToken() {
    if (this.refreshPromise) {
      return this.refreshPromise
    }

    const token = this.getToken()
    if (!token) {
      throw new Error('No token available')
    }

    this.refreshPromise = axios.post(`${API_BASE_URL}/refresh`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    }).then(response => {
      if (response.data.token) {
        this.setTokens(response.data)
      }
      this.refreshPromise = null
      return response.data
    }).catch(error => {
      this.refreshPromise = null
      this.logout()
      throw error
    })

    return this.refreshPromise
  }

  setTokens(data) {
    localStorage.setItem('token', data.token)
    localStorage.setItem('user', JSON.stringify({
      username: data.username,
      email: data.email,
      role: data.role
    }))
  }

  logout() {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    this.refreshPromise = null
  }

  getCurrentUser() {
    const user = localStorage.getItem('user')
    return user ? JSON.parse(user) : null
  }

  getToken() {
    return localStorage.getItem('token')
  }

  isTokenExpired(token) {
    if (!token) return true
    
    try {
      const payload = JSON.parse(atob(token.split('.')[1]))
      const currentTime = Date.now() / 1000
      return payload.exp < currentTime
    } catch (error) {
      return true
    }
  }

  isTokenExpiringSoon(token, bufferMinutes = 5) {
    if (!token) return true
    
    try {
      const payload = JSON.parse(atob(token.split('.')[1]))
      const currentTime = Date.now() / 1000
      const bufferTime = bufferMinutes * 60
      return payload.exp < (currentTime + bufferTime)
    } catch (error) {
      return true
    }
  }

  isAuthenticated() {
    const token = this.getToken()
    return token && !this.isTokenExpired(token)
  }

  async ensureValidToken() {
    const token = this.getToken()
    
    if (!token || this.isTokenExpired(token)) {
      throw new Error('Token expired')
    }
    
    if (this.isTokenExpiringSoon(token)) {
      try {
        await this.refreshToken()
      } catch (error) {
        throw new Error('Token refresh failed')
      }
    }
    
    return this.getToken()
  }
}

const authService = new AuthService()

export default authService