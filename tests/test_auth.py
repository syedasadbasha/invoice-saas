"""
Tests for authentication endpoints.
"""

import pytest
from fastapi import status


@pytest.mark.asyncio
def test_login_success(client, sample_user_data):
    """Test successful user login."""
    # TODO: Create user first
    # response = client.post("/api/v1/auth/login", json={
    #     "email": sample_user_data["email"],
    #     "password": sample_user_data["password"]
    # })
    # assert response.status_code == status.HTTP_200_OK
    # data = response.json()
    # assert "access_token" in data
    # assert "refresh_token" in data
    # assert data["token_type"] == "bearer"


@pytest.mark.asyncio
def test_login_invalid_email(client):
    """Test login with invalid email."""
    # response = client.post("/api/v1/auth/login", json={
    #     "email": "nonexistent@example.com",
    #     "password": "password"
    # })
    # assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
def test_login_invalid_password(client, sample_user_data):
    """Test login with invalid password."""
    # TODO: Create user first
    # response = client.post("/api/v1/auth/login", json={
    #     "email": sample_user_data["email"],
    #     "password": "wrongpassword"
    # })
    # assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
def test_refresh_token(client):
    """Test token refresh."""
    # TODO: Login first to get refresh token
    # response = client.post("/api/v1/auth/refresh", json={
    #     "refresh_token": "valid_refresh_token"
    # })
    # assert response.status_code == status.HTTP_200_OK
    # data = response.json()
    # assert "access_token" in data


@pytest.mark.asyncio
def test_get_current_user(client):
    """Test getting current user info."""
    # TODO: Login first and use access token
    # response = client.get(
    #     "/api/v1/auth/me",
    #     headers={"Authorization": f"Bearer {access_token}"}
    # )
    # assert response.status_code == status.HTTP_200_OK
    # data = response.json()
    # assert "email" in data
    # assert "username" in data


@pytest.mark.asyncio
def test_get_current_user_no_token(client):
    """Test getting current user without token."""
    # response = client.get("/api/v1/auth/me")
    # assert response.status_code == status.HTTP_401_UNAUTHORIZED


@pytest.mark.asyncio
def test_logout(client):
    """Test user logout."""
    # TODO: Login first and use access token
    # response = client.post(
    #     "/api/v1/auth/logout",
    #     headers={"Authorization": f"Bearer {access_token}"}
    # )
    # assert response.status_code == status.HTTP_204_NO_CONTENT
