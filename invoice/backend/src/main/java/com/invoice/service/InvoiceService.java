package com.invoice.service;

import com.invoice.dto.InvoiceDto;
import com.invoice.dto.InvoiceLineItemDto;
import com.invoice.entity.Customer;
import com.invoice.entity.Invoice;
import com.invoice.entity.InvoiceLineItem;
import com.invoice.repository.CustomerRepository;
import com.invoice.repository.InvoiceRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

@Service
@Transactional
public class InvoiceService {
    
    @Autowired
    private InvoiceRepository invoiceRepository;
    
    @Autowired
    private CustomerRepository customerRepository;

    public List<InvoiceDto> getAllInvoices() {
        return invoiceRepository.findAll().stream()
                .map(this::convertToDto)
                .collect(Collectors.toList());
    }

    public Optional<InvoiceDto> getInvoiceById(Long id) {
        return invoiceRepository.findById(id)
                .map(this::convertToDto);
    }

    public InvoiceDto createInvoice(InvoiceDto invoiceDto) {
        Customer customer = customerRepository.findById(invoiceDto.getCustomerId())
                .orElseThrow(() -> new RuntimeException("Customer not found"));
        
        Invoice invoice = convertToEntity(invoiceDto);
        invoice.setCustomer(customer);
        invoice.setInvoiceNumber(generateInvoiceNumber());
        
        Invoice savedInvoice = invoiceRepository.save(invoice);
        return convertToDto(savedInvoice);
    }

    public InvoiceDto updateInvoice(Long id, InvoiceDto invoiceDto) {
        Invoice invoice = invoiceRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Invoice not found"));
        
        invoice.setIssueDate(invoiceDto.getIssueDate());
        invoice.setDueDate(invoiceDto.getDueDate());
        invoice.setSubtotal(invoiceDto.getSubtotal());
        invoice.setTaxAmount(invoiceDto.getTaxAmount());
        invoice.setTotalAmount(invoiceDto.getTotalAmount());
        invoice.setStatus(invoiceDto.getStatus());
        invoice.setNotes(invoiceDto.getNotes());
        
        Invoice updatedInvoice = invoiceRepository.save(invoice);
        return convertToDto(updatedInvoice);
    }

    public void deleteInvoice(Long id) {
        invoiceRepository.deleteById(id);
    }

    public List<InvoiceDto> getInvoicesByCustomer(Long customerId) {
        return invoiceRepository.findByCustomerId(customerId).stream()
                .map(this::convertToDto)
                .collect(Collectors.toList());
    }

    public List<InvoiceDto> getOverdueInvoices() {
        return invoiceRepository.findOverdueInvoices(LocalDate.now()).stream()
                .map(this::convertToDto)
                .collect(Collectors.toList());
    }

    private String generateInvoiceNumber() {
        String prefix = "INV-" + LocalDate.now().format(DateTimeFormatter.ofPattern("yyyyMM"));
        long count = invoiceRepository.count() + 1;
        return prefix + "-" + String.format("%04d", count);
    }

    private InvoiceDto convertToDto(Invoice invoice) {
        InvoiceDto dto = new InvoiceDto();
        dto.setId(invoice.getId());
        dto.setInvoiceNumber(invoice.getInvoiceNumber());
        dto.setCustomerId(invoice.getCustomer().getId());
        dto.setCustomerName(invoice.getCustomer().getName());
        dto.setIssueDate(invoice.getIssueDate());
        dto.setDueDate(invoice.getDueDate());
        dto.setSubtotal(invoice.getSubtotal());
        dto.setTaxAmount(invoice.getTaxAmount());
        dto.setTotalAmount(invoice.getTotalAmount());
        dto.setStatus(invoice.getStatus());
        dto.setNotes(invoice.getNotes());
        
        if (invoice.getLineItems() != null) {
            dto.setLineItems(invoice.getLineItems().stream()
                    .map(this::convertLineItemToDto)
                    .collect(Collectors.toList()));
        }
        
        return dto;
    }

    private Invoice convertToEntity(InvoiceDto dto) {
        Invoice invoice = new Invoice();
        invoice.setIssueDate(dto.getIssueDate());
        invoice.setDueDate(dto.getDueDate());
        invoice.setSubtotal(dto.getSubtotal());
        invoice.setTaxAmount(dto.getTaxAmount());
        invoice.setTotalAmount(dto.getTotalAmount());
        invoice.setStatus(dto.getStatus());
        invoice.setNotes(dto.getNotes());
        
        if (dto.getLineItems() != null) {
            List<InvoiceLineItem> lineItems = dto.getLineItems().stream()
                    .map(lineItemDto -> convertLineItemToEntity(lineItemDto, invoice))
                    .collect(Collectors.toList());
            invoice.setLineItems(lineItems);
        }
        
        return invoice;
    }

    private InvoiceLineItemDto convertLineItemToDto(InvoiceLineItem lineItem) {
        InvoiceLineItemDto dto = new InvoiceLineItemDto();
        dto.setId(lineItem.getId());
        dto.setDescription(lineItem.getDescription());
        dto.setQuantity(lineItem.getQuantity());
        dto.setUnitPrice(lineItem.getUnitPrice());
        dto.setLineTotal(lineItem.getLineTotal());
        return dto;
    }

    private InvoiceLineItem convertLineItemToEntity(InvoiceLineItemDto dto, Invoice invoice) {
        InvoiceLineItem lineItem = new InvoiceLineItem();
        lineItem.setInvoice(invoice);
        lineItem.setDescription(dto.getDescription());
        lineItem.setQuantity(dto.getQuantity());
        lineItem.setUnitPrice(dto.getUnitPrice());
        lineItem.setLineTotal(dto.getLineTotal());
        return lineItem;
    }
}