"""
Pytest configuration and fixtures for testing.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db
from app.config import get_settings

# Use in-memory SQLite for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    """Override get_db dependency for testing."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function")
def db():
    """Provide database session for each test."""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.query(Base.metadata.tables).delete()
        db.commit()
        db.close()


@pytest.fixture(scope="function")
def client():
    """Provide FastAPI test client."""
    return TestClient(app)


@pytest.fixture(scope="session")
def settings():
    """Provide settings."""
    return get_settings()


@pytest.fixture
def sample_user_data():
    """Sample user data for testing."""
    return {
        "email": "test@example.com",
        "username": "testuser",
        "full_name": "Test User",
        "password": "testpassword123",
        "company_id": 1
    }


@pytest.fixture
def sample_company_data():
    """Sample company data for testing."""
    return {
        "name": "Test Company",
        "email": "company@example.com",
        "phone": "+1234567890",
        "address": "123 Test St",
        "city": "Test City",
        "state": "TS",
        "postal_code": "12345",
        "country": "Test Country",
        "gst_number": "12345678"
    }


@pytest.fixture
def sample_customer_data():
    """Sample customer data for testing."""
    return {
        "company_id": 1,
        "name": "Test Customer",
        "email": "customer@example.com",
        "phone": "+1234567890",
        "address": "456 Customer Ave",
        "city": "Customer City",
        "state": "CC",
        "postal_code": "54321",
        "gst_number": "87654321"
    }


@pytest.fixture
def sample_item_data():
    """Sample item data for testing."""
    return {
        "company_id": 1,
        "product_name": "Test Product",
        "description": "Test product description",
        "price": 100.0,
        "tax_percentage": 18.0
    }
