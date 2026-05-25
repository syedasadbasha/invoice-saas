# Invoice SaaS API

A professional, production-ready invoicing solution for businesses built with FastAPI, SQLAlchemy, and PostgreSQL.

## 🌟 Features

- **Company Management**: Support for multiple companies with independent data isolation
- **Customer Management**: Track and manage customer information with contact details
- **Invoice Management**: Create, manage, and track invoices with full lifecycle support
- **Item Management**: Manage products/services with pricing and tax calculations
- **User Authentication**: JWT-based authentication with refresh token support
- **Authorization**: Role-based access control (RBAC) with user roles
- **Tax Support**: Automatic GST/tax calculations with configurable rates
- **Multi-Tenant**: Complete multi-company support with data isolation
- **API Documentation**: Auto-generated OpenAPI/Swagger documentation
- **Logging**: Comprehensive application logging with rotation
- **Error Handling**: Professional error handling with custom exceptions
- **Docker Support**: Production-ready Docker and Docker Compose configurations

## 📋 Project Structure

```
invoice-saas/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry with middleware
│   ├── config.py               # Settings and configuration management
│   ├── security.py             # JWT and password security utilities
│   ├── exceptions.py           # Custom exception classes
│   ├── logging_config.py       # Logging configuration
│   ├── database.py             # Database configuration and session
│   ├── models/                 # SQLAlchemy ORM models
│   │   ├── company.py
│   │   ├── customer.py
│   │   ├── item.py
│   │   ├── invoice.py
│   │   └── user.py
│   ├── routes/                 # API endpoint routers
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── companies.py
│   │   ├── customers.py
│   │   ├── items.py
│   │   └── invoices.py
│   ├── schemas/                # Pydantic validation schemas
│   │   ├── auth.py
│   │   ├── user.py
│   │   ├── company.py
│   │   ├── customer.py
│   │   ├── item.py
│   │   └── invoice.py
│   └── services/               # Business logic layer
│       ├── auth_service.py
│       ├── user_service.py
│       ├── company_service.py
│       ├── customer_service.py
│       ├── item_service.py
│       └── invoice_service.py
├── tests/                      # Test suite
│   ├── test_auth.py
│   ├── test_users.py
│   ├── test_companies.py
│   ├── test_customers.py
│   ├── test_items.py
│   └── test_invoices.py
├── logs/                       # Application logs directory
├── alembic/                    # Database migrations
├── requirements.txt            # Python dependencies
├── .env.example               # Example environment variables
├── docker-compose.yml         # Docker Compose for development
├── Dockerfile                 # Production Docker image
├── Dockerfile.dev            # Development Docker image
├── .gitignore               # Git ignore rules
└── README.md                # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- PostgreSQL 12+
- Docker & Docker Compose (optional)

### Local Setup

#### 1. Clone and Setup Environment

```bash
# Clone repository
git clone <repository-url>
cd invoice-saas

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your configuration
# Important: Change SECRET_KEY for production!
```

#### 4. Setup Database

```bash
# Create database
createdb invoice_saas

# Initialize Alembic for migrations (if not done)
# alembic init alembic
# alembic upgrade head
```

#### 5. Run Application

```bash
# Development with auto-reload
uvicorn app.main:app --reload

# Production with gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 app.main:app
```

Visit `http://localhost:8000/docs` for interactive API documentation.

### Docker Setup (Recommended for Development)

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f api

# Stop services
docker-compose down
```

Services will be available at:
- **API**: http://localhost:8000
- **pgAdmin**: http://localhost:5050 (admin@example.com / admin)
- **Database**: localhost:5432

## 🔐 Security Configuration

### Environment Variables

```
# Application
ENVIRONMENT=production          # development, staging, production
DEBUG=False                     # Always False in production
SECRET_KEY=<64-char-random>    # Generate with: openssl rand -hex 32

# Database
DATABASE_URL=postgresql://user:password@host:5432/db_name

# JWT Tokens
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
ALGORITHM=HS256

# CORS
CORS_ORIGINS=["https://yourdomain.com"]  # Specific domains in production

# Logging
LOG_LEVEL=INFO                  # WARNING in production
```

### Best Practices

1. **Never commit `.env`** - Use `.env.example` as template
2. **Use strong SECRET_KEY** - At least 32 random characters
3. **Enable HTTPS** - Use reverse proxy (nginx, Caddy) in production
4. **Restrict CORS** - Only allow trusted domains
5. **Use environment variables** - All sensitive data
6. **Database backups** - Regular automated backups
7. **Monitor logs** - Set up log aggregation in production

## 📚 API Documentation

Interactive API documentation available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## 🔑 Authentication

### Login

```bash
POST /api/v1/auth/login
{
  "email": "user@example.com",
  "password": "password"
}
```

Response:
```json
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

### Using Token

Include token in requests:
```bash
Authorization: Bearer <access_token>
```

### Refresh Token

```bash
POST /api/v1/auth/refresh
{
  "refresh_token": "<refresh_token>"
}
```

## 📦 Database Models

### User
- Multi-company support
- Role-based access control
- Password hashing with bcrypt
- Active/inactive status

### Company
- Multi-tenant architecture
- Tax configuration (GST number)
- Contact and address information
- Created/updated timestamps

### Customer
- Associated with company
- Complete contact details
- GST number support
- Address management

### Item (Product/Service)
- Company-specific items
- Pricing with tax rates
- Description and metadata
- Tax percentage (default 18% GST)

### Invoice
- Complete invoice lifecycle
- Multiple line items per invoice
- Automatic tax calculations
- Status tracking (draft, sent, paid, etc.)
- Notes and metadata

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

## 🔄 Database Migrations

Using Alembic for schema management:

```bash
# Create new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1

# View migration history
alembic history
```

## 📊 Monitoring & Logging

### Log Files

Application logs are stored in `logs/` directory with rotation:
- Daily rotation
- Maximum 5 backup files
- Size limit: 10MB per file

### Log Levels

- `DEBUG`: Detailed information (development only)
- `INFO`: General information
- `WARNING`: Warning messages
- `ERROR`: Error messages
- `CRITICAL`: Critical errors

Configure in `.env`:
```
LOG_LEVEL=INFO
```

## 🚢 Deployment

### Environment Setup

```bash
# Production environment variables
ENVIRONMENT=production
DEBUG=False
LOG_LEVEL=WARNING
DATABASE_URL=<production-db-url>
SECRET_KEY=<strong-random-key>
CORS_ORIGINS=["https://yourdomain.com"]
```

### Docker Production Build

```bash
# Build image
docker build -t invoice-saas:1.0.0 .

# Run container
docker run -p 8000:8000 \
  -e DATABASE_URL=<db-url> \
  -e SECRET_KEY=<secret-key> \
  -e ENVIRONMENT=production \
  invoice-saas:1.0.0
```

### Gunicorn Configuration

```bash
gunicorn \
  -w 4 \
  -k uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 120 \
  --access-logfile - \
  --error-logfile - \
  app.main:app
```

### Reverse Proxy (nginx)

```nginx
server {
    listen 80;
    server_name api.example.com;

    client_max_body_size 10M;

    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 🐛 Troubleshooting

### Database Connection Error

```bash
# Check PostgreSQL is running
psql -U postgres

# Verify DATABASE_URL in .env
# Format: postgresql://user:password@host:port/database
```

### Port Already in Use

```bash
# Windows
netstat -ano | findstr :8000

# macOS/Linux
lsof -i :8000
```

### Module Not Found Error

```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

## 📝 Code Quality

### Linting

```bash
# Check code style
flake8 app/

# Auto-format code
black app/

# Sort imports
isort app/
```

### Type Checking

```bash
# Using Pylance (in VS Code)
# Or install and run mypy:
pip install mypy
mypy app/
```

## 🤝 Contributing

1. Create feature branch: `git checkout -b feature/amazing-feature`
2. Follow PEP 8 style guide
3. Add tests for new features
4. Ensure all tests pass: `pytest`
5. Commit: `git commit -m 'Add amazing feature'`
6. Push: `git push origin feature/amazing-feature`
7. Submit pull request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 📞 Support

For issues and questions:
1. Check existing issues on GitHub
2. Review API documentation at `/docs`
3. Check logs in `logs/` directory
4. Submit new issue with detailed information

## 🗓️ Changelog

### Version 1.0.0 (2024-01-XX)
- Initial release with core features
- Multi-company support
- JWT authentication
- Complete API documentation
- Docker support
- Database migrations

---

**Last Updated**: May 25, 2026
**Status**: Production Ready

**Activate (Windows)**:
```bash
venv\Scripts\activate
```

**Activate (macOS/Linux)**:
```bash
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Environment Variables

Update `.env` with your PostgreSQL credentials:

```
DATABASE_URL=postgresql://postgres:your_password@localhost/invoice_saas
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 4. Setup PostgreSQL Database

- Download and install PostgreSQL: https://www.postgresql.org/download/
- Create database:

```sql
CREATE DATABASE invoice_saas;
```

### 5. Run Server

```bash
uvicorn app.main:app --reload
```

The API will be available at: **http://127.0.0.1:8000**

### 6. API Documentation

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## Technologies Used

- **FastAPI**: Modern web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **PostgreSQL**: Relational database
- **Pydantic**: Data validation using Python type annotations
- **python-jose**: JWT token handling
- **passlib**: Password hashing
- **bcrypt**: Cryptographic hashing

## Development

### Install Development Dependencies

```bash
pip install -r requirements.txt
```

### Database Migrations

Database models are defined in `app/models/`. To sync models with database:

```python
# In Python shell or migration script
from app.database import Base, engine
from app.models import Company, Customer, Item, Invoice, User

Base.metadata.create_all(bind=engine)
```

## API Endpoints (Coming Soon)

- `POST /api/auth/signup` - User registration
- `POST /api/auth/login` - User login
- `GET/POST /api/companies` - Company management
- `GET/POST /api/customers` - Customer management
- `GET/POST /api/items` - Item management
- `GET/POST /api/invoices` - Invoice management

## Contributing

To contribute to this project:

1. Create a feature branch (`git checkout -b feature/AmazingFeature`)
2. Commit changes (`git commit -m 'Add AmazingFeature'`)
3. Push to branch (`git push origin feature/AmazingFeature`)
4. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues and questions, please create an issue in the repository.
