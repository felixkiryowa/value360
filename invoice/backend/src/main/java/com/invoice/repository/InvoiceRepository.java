package com.invoice.repository;

import com.invoice.entity.Invoice;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;
import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

@Repository
public interface InvoiceRepository extends JpaRepository<Invoice, Long> {
    Optional<Invoice> findByInvoiceNumber(String invoiceNumber);
    
    List<Invoice> findByCustomerId(Long customerId);
    
    List<Invoice> findByStatus(Invoice.InvoiceStatus status);
    
    @Query("SELECT i FROM Invoice i WHERE i.dueDate < ?1 AND i.status != 'PAID'")
    List<Invoice> findOverdueInvoices(LocalDate currentDate);
    
    @Query("SELECT i FROM Invoice i WHERE i.issueDate BETWEEN ?1 AND ?2")
    List<Invoice> findByDateRange(LocalDate startDate, LocalDate endDate);
    
    boolean existsByInvoiceNumber(String invoiceNumber);
}