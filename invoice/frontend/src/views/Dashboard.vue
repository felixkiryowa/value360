<template>
  <div>
    <h1 class="mb-4">Dashboard</h1>
    
    <div class="row">
      <div class="col-md-3">
        <div class="card text-white bg-primary">
          <div class="card-body">
            <h5 class="card-title">Total Customers</h5>
            <h2>{{ stats.totalCustomers }}</h2>
          </div>
        </div>
      </div>
      
      <div class="col-md-3">
        <div class="card text-white bg-success">
          <div class="card-body">
            <h5 class="card-title">Total Invoices</h5>
            <h2>{{ stats.totalInvoices }}</h2>
          </div>
        </div>
      </div>
      
      <div class="col-md-3">
        <div class="card text-white bg-warning">
          <div class="card-body">
            <h5 class="card-title">Pending Invoices</h5>
            <h2>{{ stats.pendingInvoices }}</h2>
          </div>
        </div>
      </div>
      
      <div class="col-md-3">
        <div class="card text-white bg-danger">
          <div class="card-body">
            <h5 class="card-title">Overdue Invoices</h5>
            <h2>{{ stats.overdueInvoices }}</h2>
          </div>
        </div>
      </div>
    </div>

    <div class="row mt-4">
      <div class="col-md-6">
        <div class="card">
          <div class="card-header">
            <h5>Recent Invoices</h5>
          </div>
          <div class="card-body">
            <div v-if="recentInvoices.length === 0" class="text-muted">
              No invoices found
            </div>
            <div v-else>
              <div v-for="invoice in recentInvoices" :key="invoice.id" class="mb-2">
                <router-link :to="`/invoices/${invoice.id}`" class="text-decoration-none">
                  {{ invoice.invoiceNumber }} - {{ invoice.customerName }} - ${{ invoice.totalAmount }}
                </router-link>
              </div>
            </div>
          </div>
        </div>
      </div>
      
      <div class="col-md-6">
        <div class="card">
          <div class="card-header">
            <h5>Quick Actions</h5>
          </div>
          <div class="card-body">
            <router-link to="/customers" class="btn btn-primary me-2">Add Customer</router-link>
            <router-link to="/invoices" class="btn btn-success">Create Invoice</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { customerApi, invoiceApi } from '../services/api'

export default {
  name: 'Dashboard',
  data() {
    return {
      stats: {
        totalCustomers: 0,
        totalInvoices: 0,
        pendingInvoices: 0,
        overdueInvoices: 0
      },
      recentInvoices: []
    }
  },
  async mounted() {
    await this.loadDashboardData()
  },
  methods: {
    async loadDashboardData() {
      try {
        const [customersResponse, invoicesResponse, overdueResponse] = await Promise.all([
          customerApi.getAll(),
          invoiceApi.getAll(),
          invoiceApi.getOverdue()
        ])
        
        this.stats.totalCustomers = customersResponse.data.length
        this.stats.totalInvoices = invoicesResponse.data.length
        this.stats.overdueInvoices = overdueResponse.data.length
        this.stats.pendingInvoices = invoicesResponse.data.filter(i => i.status !== 'PAID').length
        
        this.recentInvoices = invoicesResponse.data.slice(0, 5)
      } catch (error) {
        console.error('Error loading dashboard data:', error)
      }
    }
  }
}
</script>