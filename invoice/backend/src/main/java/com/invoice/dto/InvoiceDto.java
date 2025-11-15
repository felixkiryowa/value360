package com.invoice.dto;

import com.invoice.entity.Invoice;
import jakarta.validation.constraints.NotNull;
import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;

public class InvoiceDto {
    private Long id;
    private String invoiceNumber;
    
    @NotNull(message = "Customer ID is required")
    private Long customerId;
    private String customerName;
    
    @NotNull(message = "Issue date is required")
    private LocalDate issueDate;
    
    @NotNull(message = "Due date is required")
    private LocalDate dueDate;
    
    @NotNull(message = "Subtotal is required")
    private BigDecimal subtotal;
    
    private BigDecimal taxAmount;
    
    @NotNull(message = "Total amount is required")
    private BigDecimal totalAmount;
    
    private Invoice.InvoiceStatus status;
    private String notes;
    private List<InvoiceLineItemDto> lineItems;

    // Constructors
    public InvoiceDto() {}

    // Getters and Setters
    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }

    public String getInvoiceNumber() { return invoiceNumber; }
    public void setInvoiceNumber(String invoiceNumber) { this.invoiceNumber = invoiceNumber; }

    public Long getCustomerId() { return customerId; }
    public void setCustomerId(Long customerId) { this.customerId = customerId; }

    public String getCustomerName() { return customerName; }
    public void setCustomerName(String customerName) { this.customerName = customerName; }

    public LocalDate getIssueDate() { return issueDate; }
    public void setIssueDate(LocalDate issueDate) { this.issueDate = issueDate; }

    public LocalDate getDueDate() { return dueDate; }
    public void setDueDate(LocalDate dueDate) { this.dueDate = dueDate; }

    public BigDecimal getSubtotal() { return subtotal; }
    public void setSubtotal(BigDecimal subtotal) { this.subtotal = subtotal; }

    public BigDecimal getTaxAmount() { return taxAmount; }
    public void setTaxAmount(BigDecimal taxAmount) { this.taxAmount = taxAmount; }

    public BigDecimal getTotalAmount() { return totalAmount; }
    public void setTotalAmount(BigDecimal totalAmount) { this.totalAmount = totalAmount; }

    public Invoice.InvoiceStatus getStatus() { return status; }
    public void setStatus(Invoice.InvoiceStatus status) { this.status = status; }

    public String getNotes() { return notes; }
    public void setNotes(String notes) { this.notes = notes; }

    public List<InvoiceLineItemDto> getLineItems() { return lineItems; }
    public void setLineItems(List<InvoiceLineItemDto> lineItems) { this.lineItems = lineItems; }
}