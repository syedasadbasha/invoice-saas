# Development Guide

Comprehensive guide for local development and debugging of Invoice SaaS.

## Environment Setup

### Using Virtual Environment (Recommended for Development)

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate

# Verify activation
which python  # Should show venv path
```

### Using Docker (Recommended for Testing)

```bash
# Build and start services
docker-compose up -d

# View running services
docker-compose ps

# Access logs
docker-compose logs -f api

# Connect to database
docker-compose exec postgres psql -U postgres -d invoice_saas

# Stop services
docker-compose down
```

## Database Setup

### PostgreSQL Installation

**Windows:**
- Download from https://www.postgresql.org/download/windows/
- During installation, set password for `postgres` user
- Add PostgreSQL `bin` folder to PATH

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux:**
```bash
sudo apt-get install postgresql postgresql-contrib
sudo systemctl start postgresql
```

### Create Development Database

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database and user
CREATE DATABASE invoice_saas;
CREATE USER invoice_user WITH PASSWORD 'invoice_password';
GRANT ALL PRIVILEGES ON DATABASE invoice_saas TO invoice_user;

# Verify
\l  # List databases
\du # List users
\q  # Quit
```

### Initialize Tables

```bash
# Using Alembic migrations
alembic upgrade head

# Or create all tables
python -c "from app.database import init_db; init_db()"
```

## Running the Application

### Development Mode

```bash
# With auto-reload
uvicorn app.main:app --reload

# With specific host and port
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# With logging
uvicorn app.main:app --reload --log-level debug
```

### Production Mode

```bash
# With Gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000 app.main:app

# With custom settings
gunicorn \
  -w 4 \
  -k uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 120 \
  --access-logfile - \
  --error-logfile - \
  app.main:app
```

## Testing

### Running Tests

```bash
# All tests
pytest

# Specific test file
pytest tests/test_auth.py

# Specific test
pytest tests/test_auth.py::test_login_success

# With coverage
pytest --cov=app --cov-report=html

# With verbose output
pytest -vv

# With markers
pytest -m "not integration"
```

### Test Coverage

```bash
# Generate coverage report
pytest --cov=app --cov-report=term-missing

# Generate HTML report
pytest --cov=app --cov-report=html
# Open htmlcov/index.html in browser
```

### Debugging Tests

```bash
# Stop on first failure
pytest -x

# Show print statements
pytest -s

# Drop into debugger on failure
pytest --pdb

# Run last failed tests
pytest --lf
```

## Code Quality

### Linting

```bash
# Check code style
flake8 app/

# Show complexity
flake8 app/ --max-complexity=10

# Auto-fix style issues
autopep8 --in-place -r app/
```

### Formatting

```bash
# Format code
black app/

# Check without formatting
black --check app/

# Format with line length
black --line-length=100 app/
```

### Import Sorting

```bash
# Sort imports
isort app/

# Check without sorting
isort --check-only app/
```

### Type Checking

```bash
# Install mypy
pip install mypy

# Check types
mypy app/

# Strict mode
mypy --strict app/
```

## Debugging

### Using print() and logging

```python
from app.logging_config import get_logger

logger = get_logger(__name__)

# Use appropriate log level
logger.debug("Debug info")
logger.info("General info")
logger.warning("Something unexpected")
logger.error("An error occurred", exc_info=True)
```

### Using Python Debugger

```python
# Add breakpoint
import pdb; pdb.set_trace()

# In Python 3.7+
breakpoint()

# Commands:
# n - next line
# s - step into function
# c - continue
# l - list code
# p variable - print variable
# h - help
# q - quit
```

### Using VS Code Debugger

Create `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["app.main:app", "--reload"],
      "jinja": true,
      "justMyCode": true
    }
  ]
}
```

### Using PyCharm Debugger

1. Set breakpoint (click left of line number)
2. Run → Debug 'main'
3. Use debugger console

## Database Debugging

### PostgreSQL Commands

```bash
# Connect to database
psql -U invoice_user -d invoice_saas

# List tables
\dt

# Describe table
\d table_name

# Execute query
SELECT * FROM users;

# View query results
\pset pager off  # Disable pager

# Exit
\q
```

### Django ORM Queries

```python
from sqlalchemy.orm import Session
from app.models import User

# Query examples
db = Session()

# Get all
users = db.query(User).all()

# Filter
user = db.query(User).filter(User.email == 'test@example.com').first()

# Count
count = db.query(User).count()

# Order
users = db.query(User).order_by(User.created_at.desc()).all()

# Limit
users = db.query(User).limit(10).all()

# Relationships
user = db.query(User).first()
print(user.company)  # Access relationship
```

## Performance Debugging

### Database Query Analysis

```python
# Enable query logging
# In app/database.py: echo=True

# Use explain to see query plan
EXPLAIN SELECT * FROM invoices WHERE status = 'paid';

# Check query time
\timing on
```

### Memory Profiling

```bash
# Install memory profiler
pip install memory-profiler

# Profile file
python -m memory_profiler your_script.py
```

### CPU Profiling

```bash
# Install cProfile
pip install py-spy

# Profile FastAPI app
py-spy record -o profile.svg -- uvicorn app.main:app
```

## Common Issues & Solutions

### Port Already in Use

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :8000
kill -9 <PID>
```

### Database Connection Error

```bash
# Check PostgreSQL is running
# Windows: Services → PostgreSQL
# macOS: brew services list
# Linux: systemctl status postgresql

# Verify DATABASE_URL in .env
# Format: postgresql://user:password@host:port/dbname

# Test connection
psql -U postgres -h localhost
```

### Module Not Found

```bash
# Ensure virtual environment activated
which python  # Should show venv path

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check Python path
python -c "import sys; print(sys.path)"
```

### Alembic Migration Issues

```bash
# Check migration status
alembic current
alembic history

# Reset to specific version
alembic downgrade <revision>

# Mark database as current
alembic stamp head
```

## Integration with IDEs

### VS Code

Install extensions:
- Python
- Pylance
- Python Docstring Generator
- Thunder Client (for API testing)

### PyCharm

- Built-in Python support
- Integrated debugger
- Database tool
- Built-in terminal

### Vim/Neovim

- Use LSP with pylance
- Use coc.nvim for completions
- Use vim-test for testing

## Useful Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Python PEP 8](https://pep8.org/)

## Quick Commands Reference

```bash
# Setup
python -m venv venv
pip install -r requirements.txt
cp .env.example .env

# Development
uvicorn app.main:app --reload

# Testing
pytest
pytest --cov=app --cov-report=html

# Linting
black app/
isort app/
flake8 app/

# Database
alembic upgrade head
alembic revision --autogenerate -m "message"

# Docker
docker-compose up -d
docker-compose logs -f
docker-compose down
```

---

For questions or issues, refer to main README.md or open an issue on GitHub.
