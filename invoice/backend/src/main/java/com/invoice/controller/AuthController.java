package com.invoice.controller;

import com.invoice.config.JwtUtil;
import com.invoice.dto.AuthRequest;
import com.invoice.dto.AuthResponse;
import com.invoice.entity.User;
import com.invoice.service.UserService;
import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.userdetails.UserDetails;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
// @CrossOrigin(origins = "http://localhost:3000")
public class AuthController {

    @Autowired
    private AuthenticationManager authenticationManager;

    @Autowired
    private JwtUtil jwtUtil;

    @Autowired
    private UserService userService;

    @PostMapping("/login")
    // This code returns a bad request (400) response in the following cases:
    // 1. When authentication fails due to invalid credentials (wrong username/password)
    // 2. When there are errors during the authentication process
    // 3. When there are errors generating the JWT token
    // 4. When type casting of UserDetails to User fails
    public ResponseEntity<AuthResponse> login(@Valid @RequestBody AuthRequest authRequest) {
        try {
            Authentication authentication = authenticationManager.authenticate(
                    new UsernamePasswordAuthenticationToken(authRequest.getUsername(), authRequest.getPassword())
            );

            UserDetails userDetails = (UserDetails) authentication.getPrincipal();
            User user = (User) userDetails;
            String token = jwtUtil.generateToken(userDetails);

            AuthResponse response = new AuthResponse(token, user.getUsername(), user.getEmail(), user.getRole().name());
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            System.out.println("Authentication error: " + e.getMessage());
            return ResponseEntity.badRequest().build();
        }
    }

    @PostMapping("/register")
    public ResponseEntity<String> register(@RequestBody AuthRequest authRequest) {
        try {
            userService.createUser(authRequest.getUsername(), authRequest.getUsername() + "@example.com", 
                                 authRequest.getPassword(), User.Role.USER);
            return ResponseEntity.ok("User registered successfully");
        } catch (RuntimeException e) {
            return ResponseEntity.badRequest().body(e.getMessage());
        }
    }
}