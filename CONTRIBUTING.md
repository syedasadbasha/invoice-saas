# Contributing to Invoice SaaS

Thank you for your interest in contributing! This document provides guidelines for contributing to the Invoice SaaS project.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Report any violations to maintainers

## Getting Started

### Development Environment Setup

1. **Fork the repository** on GitHub
2. **Clone your fork** locally
3. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. **Install dependencies** including dev tools
   ```bash
   pip install -r requirements.txt
   ```
5. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

### Docker Development

```bash
# Start development environment
docker-compose up -d

# View logs
docker-compose logs -f api

# Run tests in container
docker-compose exec api pytest

# Stop services
docker-compose down
```

## Development Workflow

### Code Quality Standards

#### Python Style Guide
- Follow PEP 8
- Use type hints for all function parameters and return values
- Maximum line length: 100 characters
- Use meaningful variable and function names

#### Format Your Code

```bash
# Format code with black
black app/

# Sort imports
isort app/

# Check code style
flake8 app/
```

#### Type Checking

```bash
# Check types with mypy
mypy app/
```

### Writing Tests

- Write tests for all new features
- Maintain or increase code coverage
- Use descriptive test names
- Follow Arrange-Act-Assert pattern

```python
@pytest.mark.asyncio
def test_feature_description():
    """Test that feature does X when Y happens."""
    # Arrange - setup test data
    user = create_test_user()
    
    # Act - perform the action
    result = perform_action(user)
    
    # Assert - verify the result
    assert result.status == "success"
```

### Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run with coverage report
pytest --cov=app --cov-report=html

# Run with verbose output
pytest -v
```

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "add_new_column"

# Apply migrations
alembic upgrade head

# Rollback last migration
alembic downgrade -1
```

## Git Workflow

### Commit Messages

Follow conventional commits format:

```
type(scope): subject

body

footer
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

Examples:
- `feat(auth): add password reset functionality`
- `fix(invoices): correct tax calculation`
- `docs(readme): update setup instructions`

### Pull Request Process

1. **Update your branch** with latest main
   ```bash
   git fetch origin
   git rebase origin/main
   ```

2. **Push your changes**
   ```bash
   git push origin feature/amazing-feature
   ```

3. **Create Pull Request** on GitHub with:
   - Clear title and description
   - Link to related issues
   - List of changes
   - Screenshots if UI changes

4. **Address review comments** if any

5. **Wait for CI/CD** to pass (tests, linting, security checks)

6. **Merge** once approved

## Architecture Guidelines

### Project Structure

```
app/
├── routes/         # API endpoints
├── services/       # Business logic
├── models/         # Database models
├── schemas/        # Pydantic schemas
├── security.py     # Auth utilities
└── exceptions.py   # Custom exceptions
```

### Adding a New Feature

1. **Create database model** in `models/`
2. **Create Pydantic schemas** in `schemas/`
3. **Create service class** in `services/`
4. **Create API routes** in `routes/`
5. **Add tests** in `tests/`
6. **Document** in docstrings and README

Example:
```python
# models/feature.py
class Feature(Base):
    __tablename__ = "features"
    # ...

# schemas/feature.py
class FeatureCreate(BaseModel):
    # ...

# services/feature_service.py
class FeatureService:
    # ...

# routes/feature.py
@router.post("/features")
def create_feature(data: FeatureCreate, db: Session = Depends(get_db)):
    # ...
```

## Documentation

- Add docstrings to all functions and classes
- Use Google-style docstrings
- Keep README updated
- Document API changes in changelog

Example:
```python
def process_invoice(invoice_id: int, db: Session) -> Invoice:
    """
    Process an invoice and update its status.
    
    Args:
        invoice_id: ID of invoice to process
        db: Database session
        
    Returns:
        Updated Invoice object
        
    Raises:
        ResourceNotFoundError: If invoice not found
        ValidationError: If invoice data is invalid
    """
```

## Bug Reports

Include:
- Clear description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version and OS
- Error logs

## Feature Requests

Include:
- Use case description
- Why it's needed
- Proposed implementation (optional)
- Related issues or discussions

## Review Process

Maintainers will review PRs for:
- Code quality and style
- Test coverage
- Documentation
- Security concerns
- Performance impact
- Alignment with project goals

## Release Process

1. Update version in `pyproject.toml`
2. Update `CHANGELOG.md`
3. Tag release on GitHub
4. Merge to main branch
5. Docker image automatically built and pushed
6. Release notes posted

## Getting Help

- **Questions**: Open a discussion on GitHub
- **Issues**: Check existing issues first
- **Chat**: Contact maintainers on Discord/Slack
- **Documentation**: Check README and docs/

## Recognition

Contributors are recognized in:
- CHANGELOG.md
- GitHub Contributors page
- Project website (for major contributions)

Thank you for contributing to Invoice SaaS! 🎉
