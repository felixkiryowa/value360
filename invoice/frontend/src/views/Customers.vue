<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h1>Customers</h1>
      <button class="btn btn-primary" @click="showCreateModal = true">Add Customer</button>
    </div>

    <div class="card">
      <div class="card-body">
        <div class="table-responsive">
          <table class="table table-striped">
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Payment Terms</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="customer in customers" :key="customer.id">
                <td>{{ customer.name }}</td>
                <td>{{ customer.email }}</td>
                <td>{{ customer.phone || '-' }}</td>
                <td>{{ customer.paymentTerms }} days</td>
                <td>
                  <button class="btn btn-sm btn-outline-primary me-2" @click="editCustomer(customer)">
                    Edit
                  </button>
                  <button class="btn btn-sm btn-outline-danger" @click="deleteCustomer(customer.id)">
                    Delete
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Create/Edit Modal -->
    <div class="modal fade" :class="{ show: showCreateModal }" :style="{ display: showCreateModal ? 'block' : 'none' }">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">{{ editingCustomer ? 'Edit Customer' : 'Add Customer' }}</h5>
            <button type="button" class="btn-close" @click="closeModal"></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="saveCustomer">
              <div class="mb-3">
                <label class="form-label">Name *</label>
                <input type="text" class="form-control" v-model="customerForm.name" required>
              </div>
              <div class="mb-3">
                <label class="form-label">Email *</label>
                <input type="email" class="form-control" v-model="customerForm.email" required>
              </div>
              <div class="mb-3">
                <label class="form-label">Phone</label>
                <input type="text" class="form-control" v-model="customerForm.phone">
              </div>
              <div class="mb-3">
                <label class="form-label">Billing Address</label>
                <textarea class="form-control" v-model="customerForm.billingAddress" rows="3"></textarea>
              </div>
              <div class="mb-3">
                <label class="form-label">Payment Terms (days)</label>
                <input type="number" class="form-control" v-model="customerForm.paymentTerms" min="1">
              </div>
            </form>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeModal">Cancel</button>
            <button type="button" class="btn btn-primary" @click="saveCustomer">Save</button>
          </div>
        </div>
      </div>
    </div>
    <div v-if="showCreateModal" class="modal-backdrop fade show"></div>
  </div>
</template>

<script>
import { customerApi } from '../services/api'

export default {
  name: 'Customers',
  data() {
    return {
      customers: [],
      showCreateModal: false,
      editingCustomer: null,
      customerForm: {
        name: '',
        email: '',
        phone: '',
        billingAddress: '',
        paymentTerms: 30
      }
    }
  },
  async mounted() {
    await this.loadCustomers()
  },
  methods: {
    async loadCustomers() {
      try {
        const response = await customerApi.getAll()
        this.customers = response.data
      } catch (error) {
        console.error('Error loading customers:', error)
      }
    },
    editCustomer(customer) {
      this.editingCustomer = customer
      this.customerForm = { ...customer }
      this.showCreateModal = true
    },
    async saveCustomer() {
      try {
        if (this.editingCustomer) {
          await customerApi.update(this.editingCustomer.id, this.customerForm)
        } else {
          await customerApi.create(this.customerForm)
        }
        await this.loadCustomers()
        this.closeModal()
      } catch (error) {
        console.error('Error saving customer:', error)
      }
    },
    async deleteCustomer(id) {
      if (confirm('Are you sure you want to delete this customer?')) {
        try {
          await customerApi.delete(id)
          await this.loadCustomers()
        } catch (error) {
          console.error('Error deleting customer:', error)
        }
      }
    },
    closeModal() {
      this.showCreateModal = false
      this.editingCustomer = null
      this.customerForm = {
        name: '',
        email: '',
        phone: '',
        billingAddress: '',
        paymentTerms: 30
      }
    }
  }
}
</script>