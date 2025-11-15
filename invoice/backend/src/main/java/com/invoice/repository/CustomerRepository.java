package com.invoice.repository;

import com.invoice.entity.Customer;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.stereotype.Repository;
import java.util.List;
import java.util.Optional;

@Repository
public interface CustomerRepository extends JpaRepository<Customer, Long> {
    Optional<Customer> findByEmail(String email);
    
    @Query("SELECT c FROM Customer c WHERE c.name LIKE %?1% OR c.email LIKE %?1%")
    List<Customer> findByNameOrEmailContaining(String searchTerm);
    
    boolean existsByEmail(String email);
}