<template>
  <div class="login-container">
    <div class="container-fluid h-100">
      <div class="row h-100 align-items-center justify-content-center">
        <div class="col-12 col-sm-8 col-md-6 col-lg-5 col-xl-4">
          <div class="login-card">
            <div class="card-header text-center">
              <div class="logo-container mb-3">
                <div class="logo-icon">
                  <i class="fas fa-file-invoice-dollar"></i>
                </div>
              </div>
              <h2 class="brand-title">Invoice System</h2>
              <p class="brand-subtitle">Welcome back! Please sign in to continue</p>
            </div>
            
            <div class="card-body">
              <form @submit.prevent="handleLogin" novalidate>
                <div class="form-floating mb-3">
                  <input
                    type="text"
                    class="form-control"
                    :class="{ 'is-invalid': error && !loginForm.username }"
                    id="username"
                    placeholder="Username"
                    v-model="loginForm.username"
                    required
                    :disabled="loading"
                    autocomplete="username"
                  >
                  <label for="username">
                    <i class="fas fa-user me-2"></i>Username
                  </label>
                </div>
                
                <div class="form-floating mb-4">
                  <input
                    type="password"
                    class="form-control"
                    :class="{ 'is-invalid': error && !loginForm.password }"
                    id="password"
                    placeholder="Password"
                    v-model="loginForm.password"
                    required
                    :disabled="loading"
                    autocomplete="current-password"
                  >
                  <label for="password">
                    <i class="fas fa-lock me-2"></i>Password
                  </label>
                </div>
                
                <div v-if="error" class="alert alert-danger d-flex align-items-center mb-4" role="alert">
                  <i class="fas fa-exclamation-triangle me-2"></i>
                  <div>{{ error }}</div>
                </div>
                
                <button
                  type="submit"
                  class="btn btn-primary btn-lg w-100 mb-3"
                  :disabled="loading || !loginForm.username || !loginForm.password"
                >
                  <span v-if="loading" class="spinner-border spinner-border-sm me-2" role="status"></span>
                  <i v-else class="fas fa-sign-in-alt me-2"></i>
                  {{ loading ? 'Signing in...' : 'Sign In' }}
                </button>
              </form>
              
              <div class="demo-credentials">
                <div class="text-center">
                  <small class="text-muted">
                    <i class="fas fa-info-circle me-1"></i>
                    Demo: <strong>admin</strong> / <strong>password</strong>
                  </small>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { useAuthStore } from '../store/auth'

export default {
  name: 'Login',
  setup() {
    const authStore = useAuthStore()
    return { authStore }
  },
  data() {
    return {
      loginForm: {
        username: '',
        password: ''
      },
      loading: false,
      error: null
    }
  },
  methods: {
    async handleLogin() {
      if (!this.loginForm.username || !this.loginForm.password) {
        this.error = 'Please enter both username and password'
        return
      }

      this.loading = true
      this.error = null
      
      try {
        await this.authStore.login(this.loginForm.username, this.loginForm.password)
        this.$router.push({ name: 'Dashboard' })
      } catch (error) {
        console.error('Login error:', error)
        this.error = error.response?.data?.message || 'Invalid username or password. Please try again.'
      } finally {
        this.loading = false
      }
    }
  },
  mounted() {
    // Focus on username field when component mounts
    this.$nextTick(() => {
      const usernameInput = document.getElementById('username')
      if (usernameInput) {
        usernameInput.focus()
      }
    })
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  position: relative;
  overflow: hidden;
}

.login-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grain" width="100" height="100" patternUnits="userSpaceOnUse"><circle cx="50" cy="50" r="1" fill="%23ffffff" opacity="0.1"/></pattern></defs><rect width="100" height="100" fill="url(%23grain)"/></svg>') repeat;
  pointer-events: none;
}

.login-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  border-radius: 20px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: transform 0.3s ease;
}

.login-card:hover {
  transform: translateY(-5px);
}

.card-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 2rem 2rem 1.5rem;
  border: none;
}

.logo-container {
  margin-bottom: 1rem;
}

.logo-icon {
  width: 60px;
  height: 60px;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  font-size: 24px;
}

.brand-title {
  font-size: 1.75rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.brand-subtitle {
  font-size: 0.9rem;
  opacity: 0.9;
  margin-bottom: 0;
}

.card-body {
  padding: 2rem;
}

.form-floating {
  position: relative;
}

.form-floating > .form-control {
  height: 58px;
  border: 2px solid #e9ecef;
  border-radius: 12px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-floating > .form-control:focus {
  border-color: #667eea;
  box-shadow: 0 0 0 0.25rem rgba(102, 126, 234, 0.15);
}

.form-floating > label {
  color: #6c757d;
  font-weight: 500;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1.1rem;
  padding: 0.75rem 1.5rem;
  transition: all 0.3s ease;
  position: relative;
  overflow: hidden;
}

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
}

.btn-primary:active {
  transform: translateY(0);
}

.btn-primary:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.alert {
  border: none;
  border-radius: 10px;
  font-weight: 500;
}

.alert-danger {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
  color: white;
}

.demo-credentials {
  margin-top: 1.5rem;
  padding-top: 1.5rem;
  border-top: 1px solid #e9ecef;
}

.demo-credentials small {
  font-size: 0.85rem;
}

/* Responsive adjustments */
@media (max-width: 576px) {
  .login-card {
    margin: 1rem;
    border-radius: 15px;
  }
  
  .card-header {
    padding: 1.5rem 1.5rem 1rem;
  }
  
  .card-body {
    padding: 1.5rem;
  }
  
  .brand-title {
    font-size: 1.5rem;
  }
  
  .logo-icon {
    width: 50px;
    height: 50px;
    font-size: 20px;
  }
}

@media (max-height: 600px) {
  .login-container {
    padding: 1rem 0;
  }
  
  .card-header {
    padding: 1rem 2rem 0.5rem;
  }
  
  .logo-container {
    margin-bottom: 0.5rem;
  }
}
</style>