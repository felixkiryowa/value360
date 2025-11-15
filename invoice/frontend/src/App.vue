<template>
  <div id="app">
    <nav v-if="isAuthenticated" class="navbar navbar-expand-lg navbar-dark bg-primary">
      <div class="container">
        <router-link class="navbar-brand" to="/">Invoice System</router-link>
        <div class="navbar-nav me-auto">
          <router-link class="nav-link" to="/">Dashboard</router-link>
          <router-link class="nav-link" to="/customers">Customers</router-link>
          <router-link class="nav-link" to="/invoices">Invoices</router-link>
        </div>
        <div class="navbar-nav">
          <span class="navbar-text me-3">Welcome, {{ currentUser?.username }}</span>
          <button class="btn btn-outline-light btn-sm" @click="handleLogout">Logout</button>
        </div>
      </div>
    </nav>
    
    <div :class="isAuthenticated ? 'container mt-4' : ''">
      <router-view />
    </div>
  </div>
</template>

<script>
import { useAuthStore } from './store/auth'
import { computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'App',
  setup() {
    const authStore = useAuthStore()
    const router = useRouter()
    
    const isAuthenticated = computed(() => authStore.isLoggedIn)
    const currentUser = computed(() => authStore.currentUser)
    
    const handleLogout = () => {
      authStore.logout()
      router.push('/login')
    }
    
    onMounted(() => {
      authStore.checkAuth()
    })
    
    return {
      isAuthenticated,
      currentUser,
      handleLogout
    }
  }
}
</script>

<style>
#app {
  min-height: 100vh;
  background-color: #f8f9fa;
}
</style>