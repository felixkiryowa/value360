<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h1>Invoices</h1>
      <button class="btn btn-primary" @click="showCreateModal = true">Create Invoice</button>
    </div>

    <div class="card">
      <div class="card-body">
        <div class="table-responsive">
          <table class="table table-striped">
            <thead>
              <tr>
                <th>Invoice #</th>
                <th>Customer</th>
                <th>Issue Date</th>
                <th>Due Date</th>
                <th>Amount</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="invoice in invoices" :key="invoice.id">
                <td>{{ invoice.invoiceNumber }}</td>
                <td>{{ invoice.customerName }}</td>
                <td>{{ formatDate(invoice.issueDate) }}</td>
                <td>{{ formatDate(invoice.dueDate) }}</td>
                <td>${{ invoice.totalAmount }}</td>
                <td>
                  <span class="badge" :class="getStatusClass(invoice.status)">
                    {{ invoice.status }}
                  </span>
                </td>
                <td>
                  <router-link :to="`/invoices/${invoice.id}`" class="btn btn-sm btn-outline-primary me-2">
                    View
                  </router-link>
                  <button class="btn btn-sm btn-outline-danger" @click="deleteInvoice(invoice.id)">
                    Delete
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Create Invoice Modal -->
    <div class="modal fade" :class="{ show: showCreateModal }" :style="{ display: showCreateModal ? 'block' : 'none' }">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Create Invoice</h5>
            <button type="button" class="btn-close" @click="closeModal"></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="saveInvoice">
              <div class="row">
                <div class="col-md-6">
                  <div class="mb-3">
                    <label class="form-label">Customer *</label>
                    <select class="form-select" v-model="invoiceForm.customerId" required>
                      <option value="">Select Customer</option>
                      <option v-for="customer in customers" :key="customer.id" :value="customer.id">
                        {{ customer.name }}
                      </option>
                    </select>
                  </div>
                </div>
                <div class="col-md-6">
                  <div class="mb-3">
                    <label class="form-label">Issue Date *</label>
                    <input type="date" class="form-control" v-model="invoiceForm.issueDate" required>
                  </div>
                </div>
              </div>
              <div class="row">
                <div class="col-md-6">
                  <div class="mb-3">
                    <label class="form-label">Due Date *</label>
                    <input type="date" class="form-control" v-model="invoiceForm.dueDate" required>
                  </div>
                </div>
                <div class="col-md-6">
                  <div class="mb-3">
                    <label class="form-label">Status</label>
                    <select class="form-select" v-model="invoiceForm.status">
                      <option value="DRAFT">Draft</option>
                      <option value="SENT">Sent</option>
                      <option value="PAID">Paid</option>
                    </select>
                  </div>
                </div>
              </div>
              <div class="mb-3">
                <label class="form-label">Notes</label>
                <textarea class="form-control" v-model="invoiceForm.notes" rows="3"></textarea>
              </div>
              
              <!-- Line Items -->
              <h6>Line Items</h6>
              <div v-for="(item, index) in invoiceForm.lineItems" :key="index" class="row mb-2">
                <div class="col-md-4">
                  <input type="text" class="form-control" v-model="item.description" placeholder="Description" required>
                </div>
                <div class="col-md-2">
                  <input type="number" class="form-control" v-model="item.quantity" placeholder="Qty" step="0.01" required>
                </div>
                <div class="col-md-2">
                  <input type="number" class="form-control" v-model="item.unitPrice" placeholder="Price" step="0.01" required>
                </div>
                <div class="col-md-2">
                  <input type="number" class="form-control" :value="item.quantity * item.unitPrice" readonly>
                </div>
                <div class="col-md-2">
                  <button type="button" class="btn btn-sm btn-outline-danger" @click="removeLineItem(index)">
                    Remove
                  </button>
                </div>
              </div>
              <button type="button" class="btn btn-sm btn-outline-primary mb-3" @click="addLineItem">
                Add Line Item
              </button>
              
              <div class="row">
                <div class="col-md-6 offset-md-6">
                  <div class="mb-2">
                    <strong>Subtotal: ${{ calculateSubtotal() }}</strong>
                  </div>
                  <div class="mb-2">
                    Tax: $<input type="number" v-model="invoiceForm.taxAmount" step="0.01" class="form-control d-inline" style="width: 100px;">
                  </div>
                  <div class="mb-2">
                    <strong>Total: ${{ calculateTotal() }}</strong>
                  </div>
                </div>
              </div>
            </form>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeModal">Cancel</button>
            <button type="button" class="btn btn-primary" @click="saveInvoice">Create Invoice</button>
          </div>
        </div>
      </div>
    </div>
    <div v-if="showCreateModal" class="modal-backdrop fade show"></div>
  </div>
</template>

<script>
import { invoiceApi, customerApi } from '../services/api'

export default {
  name: 'Invoices',
  data() {
    return {
      invoices: [],
      customers: [],
      showCreateModal: false,
      invoiceForm: {
        customerId: '',
        issueDate: '',
        dueDate: '',
        status: 'DRAFT',
        notes: '',
        taxAmount: 0,
        lineItems: [
          { description: '', quantity: 1, unitPrice: 0 }
        ]
      }
    }
  },
  async mounted() {
    await this.loadInvoices()
    await this.loadCustomers()
  },
  methods: {
    async loadInvoices() {
      try {
        const response = await invoiceApi.getAll()
        this.invoices = response.data
      } catch (error) {
        console.error('Error loading invoices:', error)
      }
    },
    async loadCustomers() {
      try {
        const response = await customerApi.getAll()
        this.customers = response.data
      } catch (error) {
        console.error('Error loading customers:', error)
      }
    },
    async saveInvoice() {
      try {
        const subtotal = this.calculateSubtotal()
        const total = this.calculateTotal()
        
        const invoiceData = {
          ...this.invoiceForm,
          subtotal: subtotal,
          totalAmount: total,
          lineItems: this.invoiceForm.lineItems.map(item => ({
            ...item,
            lineTotal: item.quantity * item.unitPrice
          }))
        }
        
        await invoiceApi.create(invoiceData)
        await this.loadInvoices()
        this.closeModal()
      } catch (error) {
        console.error('Error saving invoice:', error)
      }
    },
    async deleteInvoice(id) {
      if (confirm('Are you sure you want to delete this invoice?')) {
        try {
          await invoiceApi.delete(id)
          await this.loadInvoices()
        } catch (error) {
          console.error('Error deleting invoice:', error)
        }
      }
    },
    addLineItem() {
      this.invoiceForm.lineItems.push({ description: '', quantity: 1, unitPrice: 0 })
    },
    removeLineItem(index) {
      this.invoiceForm.lineItems.splice(index, 1)
    },
    calculateSubtotal() {
      return this.invoiceForm.lineItems.reduce((sum, item) => {
        return sum + (item.quantity * item.unitPrice)
      }, 0).toFixed(2)
    },
    calculateTotal() {
      const subtotal = parseFloat(this.calculateSubtotal())
      const tax = parseFloat(this.invoiceForm.taxAmount) || 0
      return (subtotal + tax).toFixed(2)
    },
    formatDate(dateString) {
      return new Date(dateString).toLocaleDateString()
    },
    getStatusClass(status) {
      const classes = {
        'DRAFT': 'bg-secondary',
        'SENT': 'bg-primary',
        'PAID': 'bg-success',
        'OVERDUE': 'bg-danger'
      }
      return classes[status] || 'bg-secondary'
    },
    closeModal() {
      this.showCreateModal = false
      this.invoiceForm = {
        customerId: '',
        issueDate: '',
        dueDate: '',
        status: 'DRAFT',
        notes: '',
        taxAmount: 0,
        lineItems: [
          { description: '', quantity: 1, unitPrice: 0 }
        ]
      }
    }
  }
}
</script>