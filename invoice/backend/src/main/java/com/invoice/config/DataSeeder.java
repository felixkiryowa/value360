package com.invoice.config;

import com.invoice.entity.User;
import com.invoice.service.UserService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.CommandLineRunner;
import org.springframework.stereotype.Component;

@Component
public class DataSeeder implements CommandLineRunner {

    @Autowired
    private UserService userService;

    @Override
    public void run(String... args) throws Exception {
        // Create default admin user if not exists
        try {
            userService.createUser("admin", "admin@invoice.com", "password", User.Role.ADMIN);
            System.out.println("Default admin user created: admin/password");
        } catch (RuntimeException e) {
            System.out.println("Admin user already exists");
        }
    }
}