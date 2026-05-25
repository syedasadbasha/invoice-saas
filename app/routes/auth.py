"""
Authentication routes for user login and token management.
"""

from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from datetime import timedelta

from app.database import get_db
from app.schemas.auth import LoginRequest, TokenResponse, RefreshTokenRequest
from app.schemas.user import UserResponse
from app.security import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    verify_token,
    get_current_user
)
from app.exceptions import AuthenticationError, ResourceNotFoundError
from app.logging_config import get_logger

router = APIRouter()
logger = get_logger(__name__)


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="User Login",
    description="Authenticate user with email and password"
)
async def login(
    credentials: LoginRequest,
    db: Session = Depends(get_db)
):
    """
    Login endpoint that authenticates user and returns JWT tokens.
    
    - **email**: User email address
    - **password**: User password
    
    Returns access and refresh tokens.
    """
    # TODO: Implement user lookup in database
    # user = db.query(User).filter(User.email == credentials.email).first()
    # if not user:
    #     logger.warning(f"Login attempt with invalid email: {credentials.email}")
    #     raise AuthenticationError("Invalid email or password")
    # if not verify_password(credentials.password, user.hashed_password):
    #     logger.warning(f"Failed login attempt for user: {credentials.email}")
    #     raise AuthenticationError("Invalid email or password")
    
    logger.info(f"User login attempt: {credentials.email}")
    
    # Create tokens
    # access_token = create_access_token(data={"sub": user.email, "user_id": user.id})
    # refresh_token = create_refresh_token(data={"sub": user.email, "user_id": user.id})
    
    # return {
    #     "access_token": access_token,
    #     "refresh_token": refresh_token,
    #     "token_type": "bearer",
    #     "expires_in": 30 * 60
    # }


@router.post(
    "/refresh",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="Refresh Token",
    description="Get new access token using refresh token"
)
async def refresh_token(request: RefreshTokenRequest):
    """
    Refresh access token using a valid refresh token.
    
    - **refresh_token**: Valid refresh token
    
    Returns new access token.
    """
    # Verify refresh token
    payload = verify_token(request.refresh_token, token_type="refresh")
    
    # Create new access token
    access_token = create_access_token(
        data={"sub": payload.get("sub"), "user_id": payload.get("user_id")}
    )
    
    logger.info(f"Token refreshed for user: {payload.get('sub')}")
    
    return {
        "access_token": access_token,
        "refresh_token": request.refresh_token,
        "token_type": "bearer",
        "expires_in": 30 * 60
    }


@router.get(
    "/me",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
    summary="Get Current User",
    description="Get authenticated user information"
)
async def get_current_user_info(
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get information about the currently authenticated user.
    
    Requires valid JWT access token in Authorization header.
    """
    # TODO: Implement user lookup
    # user = db.query(User).filter(User.id == current_user["user_id"]).first()
    # if not user:
    #     raise ResourceNotFoundError("User")
    # return user
    
    logger.info(f"User info requested: {current_user.get('sub')}")


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Logout",
    description="Logout user (token blacklist)"
)
async def logout(current_user: dict = Depends(get_current_user)):
    """
    Logout user and invalidate current session.
    
    Note: In this implementation, logout is handled client-side by removing the token.
    For server-side logout, implement token blacklist using Redis or database.
    """
    logger.info(f"User logged out: {current_user.get('sub')}")
