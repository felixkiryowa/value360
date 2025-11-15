# Project Structure

## Backend (Spring Boot)
```
invoice-backend/
├── src/main/java/com/company/invoice/
│   ├── InvoiceApplication.java
│   ├── config/
│   │   ├── SecurityConfig.java
│   │   └── WebConfig.java
│   ├── controller/
│   │   ├── InvoiceController.java
│   │   ├── CustomerController.java
│   │   └── PaymentController.java
│   ├── service/
│   │   ├── InvoiceService.java
│   │   ├── CustomerService.java
│   │   └── PaymentService.java
│   ├── repository/
│   │   ├── InvoiceRepository.java
│   │   ├── CustomerRepository.java
│   │   └── PaymentRepository.java
│   ├── entity/
│   │   ├── Invoice.java
│   │   ├── Customer.java
│   │   ├── Payment.java
│   │   └── User.java
│   └── dto/
│       ├── InvoiceDto.java
│       ├── CustomerDto.java
│       └── PaymentDto.java
├── src/main/resources/
│   ├── application.yml
│   └── db/changelog/
│       ├── db.changelog-master.xml
│       └── v1.0/
│           ├── 001-create-users-table.xml
│           ├── 002-create-customers-table.xml
│           ├── 003-create-invoices-table.xml
│           └── 004-create-payments-table.xml
└── pom.xml
```

## Frontend (Vue.js)
```
invoice-frontend/
├── src/
│   ├── components/
│   │   ├── common/
│   │   │   ├── Navbar.vue
│   │   │   └── Sidebar.vue
│   │   ├── invoice/
│   │   │   ├── InvoiceForm.vue
│   │   │   ├── InvoiceList.vue
│   │   │   └── InvoiceDetail.vue
│   │   ├── customer/
│   │   │   ├── CustomerForm.vue
│   │   │   └── CustomerList.vue
│   │   └── payment/
│   │       ├── PaymentForm.vue
│   │       └── PaymentList.vue
│   ├── views/
│   │   ├── Dashboard.vue
│   │   ├── Invoices.vue
│   │   ├── Customers.vue
│   │   └── Reports.vue
│   ├── services/
│   │   ├── api.js
│   │   ├── invoiceService.js
│   │   ├── customerService.js
│   │   └── authService.js
│   ├── router/
│   │   └── index.js
│   ├── store/
│   │   └── index.js
│   ├── assets/
│   │   └── styles/
│   │       └── main.scss
│   ├── App.vue
│   └── main.js
├── public/
│   └── index.html
├── package.json
└── vite.config.js
```

## Key Dependencies

### Backend (pom.xml)
```xml
<dependencies>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-web</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-data-jpa</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-security</artifactId>
    </dependency>
    <dependency>
        <groupId>org.liquibase</groupId>
        <artifactId>liquibase-core</artifactId>
    </dependency>
    <dependency>
        <groupId>org.postgresql</groupId>
        <artifactId>postgresql</artifactId>
    </dependency>
    <dependency>
        <groupId>io.jsonwebtoken</groupId>
        <artifactId>jjwt-api</artifactId>
        <version>0.11.5</version>
    </dependency>
</dependencies>
```

### Frontend (package.json)
```json
{
  "dependencies": {
    "vue": "^3.3.0",
    "vue-router": "^4.2.0",
    "pinia": "^2.1.0",
    "bootstrap": "^5.3.0",
    "bootstrap-vue-next": "^0.14.0",
    "axios": "^1.5.0"
  },
  "devDependencies": {
    "@vitejs/plugin-vue": "^4.4.0",
    "vite": "^4.4.0",
    "sass": "^1.66.0"
  }
}
```