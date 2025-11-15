# Technical Specifications

## Database Schema
### Core Tables:
- **customers** - Customer information and billing details
- **invoices** - Invoice header information
- **invoice_line_items** - Individual line items per invoice
- **payments** - Payment records and transactions
- **tax_rates** - Tax configuration by region
- **users** - System user accounts and roles
- **audit_logs** - System activity tracking

## API Endpoints
### Invoice Management
- `POST /api/invoices` - Create new invoice
- `GET /api/invoices/{id}` - Retrieve invoice details
- `PUT /api/invoices/{id}` - Update invoice
- `DELETE /api/invoices/{id}` - Cancel invoice
- `POST /api/invoices/{id}/send` - Email invoice to customer

### Payment Processing
- `POST /api/payments` - Record payment
- `GET /api/payments/{id}` - Get payment details
- `POST /api/invoices/{id}/payments` - Apply payment to invoice

### Reporting
- `GET /api/reports/aging` - Accounts receivable aging
- `GET /api/reports/revenue` - Revenue analytics
- `GET /api/reports/tax` - Tax reporting data

## Technology Stack
- **Backend:** Java 17+ with Spring Boot 3.x
- **Database:** PostgreSQL with HikariCP connection pooling
- **Database Migrations:** Liquibase for schema versioning
- **Frontend:** Vue.js 3 with Composition API
- **UI Framework:** Bootstrap 5 with Vue Bootstrap
- **Build Tools:** Maven (backend), Vite (frontend)
- **Payment Processing:** Stripe API integration
- **Email Service:** Spring Mail with SendGrid or AWS SES
- **File Storage:** AWS S3 for invoice PDFs
- **Authentication:** Spring Security with JWT tokens

## Spring Boot Configuration
### Key Dependencies
- `spring-boot-starter-web` - REST API endpoints
- `spring-boot-starter-data-jpa` - Database operations
- `spring-boot-starter-security` - Authentication/authorization
- `spring-boot-starter-mail` - Email functionality
- `liquibase-core` - Database migrations
- `postgresql` - Database driver
- `spring-boot-starter-validation` - Input validation

### Application Properties
```yaml
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/invoicing
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}
  jpa:
    hibernate:
      ddl-auto: validate
    show-sql: false
  liquibase:
    change-log: classpath:db/changelog/db.changelog-master.xml
```

## Liquibase Migration Structure
```
src/main/resources/db/changelog/
├── db.changelog-master.xml
├── v1.0/
│   ├── 001-create-users-table.xml
│   ├── 002-create-customers-table.xml
│   ├── 003-create-invoices-table.xml
│   └── 004-create-payments-table.xml
```

## Vue.js Frontend Structure
```
src/
├── components/
│   ├── Invoice/
│   ├── Customer/
│   └── Payment/
├── views/
│   ├── Dashboard.vue
│   ├── InvoiceList.vue
│   └── CustomerList.vue
├── services/
│   └── api.js
└── main.js
```

## Security Requirements
- HTTPS encryption for all communications
- Spring Security with JWT authentication
- Input validation using Bean Validation
- SQL injection prevention via JPA/Hibernate
- CORS configuration for Vue.js frontend
- Rate limiting with Spring Boot Actuator