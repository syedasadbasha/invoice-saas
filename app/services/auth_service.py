"""
Authentication service with business logic for user authentication.
"""

from sqlalchemy.orm import Session
from typing import Optional, Dict, Any

from app.models.user import User
from app.security import hash_password, verify_password
from app.exceptions import AuthenticationError, ConflictError, ResourceNotFoundError
from app.logging_config import get_logger

logger = get_logger(__name__)


class AuthService:
    """Service for authentication operations."""
    
    @staticmethod
    def authenticate_user(
        email: str,
        password: str,
        db: Session
    ) -> User:
        """
        Authenticate user with email and password.
        
        Args:
            email: User email
            password: Plain text password
            db: Database session
            
        Returns:
            User object if authentication successful
            
        Raises:
            AuthenticationError: If credentials are invalid
        """
        user = db.query(User).filter(User.email == email).first()
        
        if not user:
            logger.warning(f"Authentication failed: user not found - {email}")
            raise AuthenticationError("Invalid email or password")
        
        if not verify_password(password, user.hashed_password):
            logger.warning(f"Authentication failed: invalid password - {email}")
            raise AuthenticationError("Invalid email or password")
        
        if not user.is_active:
            logger.warning(f"Authentication failed: user inactive - {email}")
            raise AuthenticationError("User account is inactive")
        
        logger.info(f"User authenticated successfully: {email}")
        return user
    
    @staticmethod
    def create_user(
        email: str,
        username: str,
        full_name: str,
        password: str,
        company_id: int,
        db: Session
    ) -> User:
        """
        Create a new user account.
        
        Args:
            email: User email
            username: Username
            full_name: Full name
            password: Plain text password
            company_id: Company ID
            db: Database session
            
        Returns:
            Newly created User object
            
        Raises:
            ConflictError: If email or username already exists
        """
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            logger.warning(f"User creation failed: email already exists - {email}")
            raise ConflictError(f"Email {email} is already registered")
        
        existing_username = db.query(User).filter(User.username == username).first()
        if existing_username:
            logger.warning(f"User creation failed: username already exists - {username}")
            raise ConflictError(f"Username {username} is already taken")
        
        # Hash password
        hashed_password = hash_password(password)
        
        # Create user
        user = User(
            email=email,
            username=username,
            full_name=full_name,
            hashed_password=hashed_password,
            company_id=company_id,
            is_active=True,
            is_superuser=False
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        
        logger.info(f"New user created: {email}")
        return user
    
    @staticmethod
    def change_password(
        user_id: int,
        old_password: str,
        new_password: str,
        db: Session
    ) -> None:
        """
        Change user password.
        
        Args:
            user_id: User ID
            old_password: Current password
            new_password: New password
            db: Database session
            
        Raises:
            ResourceNotFoundError: If user not found
            AuthenticationError: If old password is incorrect
        """
        user = db.query(User).filter(User.id == user_id).first()
        
        if not user:
            raise ResourceNotFoundError("User")
        
        if not verify_password(old_password, user.hashed_password):
            logger.warning(f"Password change failed: invalid old password - {user.email}")
            raise AuthenticationError("Current password is incorrect")
        
        user.hashed_password = hash_password(new_password)
        db.commit()
        
        logger.info(f"Password changed for user: {user.email}")
