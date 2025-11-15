# Invoice Management System

A complete invoicing system built with Java Spring Boot backend and Vue.js frontend.

## Technology Stack

### Backend
- Java 17+ with Spring Boot 3.x
- PostgreSQL database
- Liquibase for database migrations
- Spring Security with JWT authentication
- Maven for dependency management

### Frontend
- Vue.js 3 with Composition API
- Bootstrap 5 for UI components
- Axios for API communication
- Vite for build tooling

## Setup Instructions

### Prerequisites
- Java 17+
- Node.js 18+
- PostgreSQL 12+
- Maven 3.6+

### Database Setup
1. Create PostgreSQL database:
```sql
CREATE DATABASE invoicing;
CREATE USER invoice_user WITH PASSWORD 'invoice_pass';
GRANT ALL PRIVILEGES ON DATABASE invoicing TO invoice_user;
```

### Backend Setup
1. Navigate to backend directory:
```bash
cd backend
```

2. Set environment variables:
```bash
export DB_USERNAME=invoice_user
export DB_PASSWORD=invoice_pass
export JWT_SECRET=mySecretKey
```

3. Run the application:
```bash
mvn spring-boot:run
```

The backend will start on http://localhost:8080

### Frontend Setup
1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm run dev
```

The frontend will start on http://localhost:3000

### Default Login Credentials
- **Username**: admin
- **Password**: password
- **Role**: Admin

The system automatically creates this user on first startup.

## Features

### Implemented
- ✅ JWT Authentication & Authorization
- ✅ User management with roles
- ✅ Customer management (CRUD operations)
- ✅ Invoice creation with line items
- ✅ Dashboard with statistics
- ✅ Responsive Bootstrap UI
- ✅ Database migrations with Liquibase
- ✅ REST API endpoints with security

### Core Functionality
- **Authentication**: JWT-based login/logout system
- **User Roles**: Admin, Finance Manager, User roles
- **Customer Management**: Create and manage customers
- **Invoice Generation**: Automatic numbering and calculations
- **Line Items**: Multiple items per invoice with totals
- **Status Tracking**: Draft, Sent, Paid, Overdue statuses
- **Dashboard**: Key metrics and recent activity
- **Security**: Protected routes and API endpoints

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login (returns JWT token)
- `POST /api/auth/register` - User registration

### Customers (Protected)
- `GET /api/customers` - Get all customers
- `POST /api/customers` - Create customer
- `GET /api/customers/{id}` - Get customer by ID
- `PUT /api/customers/{id}` - Update customer
- `DELETE /api/customers/{id}` - Delete customer

### Invoices
- `GET /api/invoices` - Get all invoices
- `POST /api/invoices` - Create invoice
- `GET /api/invoices/{id}` - Get invoice by ID
- `PUT /api/invoices/{id}` - Update invoice
- `DELETE /api/invoices/{id}` - Delete invoice
- `GET /api/invoices/overdue` - Get overdue invoices

## Database Schema

The system uses the following main tables:
- `customers` - Customer information
- `invoices` - Invoice headers
- `invoice_line_items` - Invoice line items
- `payments` - Payment records
- `users` - System users

## Development

### Adding New Features
1. Backend: Add entities, repositories, services, and controllers
2. Frontend: Create Vue components and update API services
3. Database: Create Liquibase migration files

### Testing
- Backend: Run `mvn test`
- Frontend: Run `npm run test` (when tests are added)

## Production Deployment

### Backend
1. Build JAR: `mvn clean package`
2. Run: `java -jar target/invoice-backend-1.0.0.jar`

### Frontend
1. Build: `npm run build`
2. Serve the `dist` folder with a web server

## License
MIT License