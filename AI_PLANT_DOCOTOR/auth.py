"""
Authentication and authorization module for AI Plant Doctor.
Handles user registration, login, JWT tokens, and role-based access control.
"""

import jwt
from datetime import datetime, timedelta
from functools import wraps
from flask import request, jsonify
from config import current_config

class AuthManager:
    """Manage user authentication and JWT tokens."""
    
    @staticmethod
    def generate_token(user_id, username, expires_in_hours=None):
        """
        Generate JWT token for user.
        
        Args:
            user_id: User ID
            username: Username
            expires_in_hours: Token expiration time in hours
            
        Returns:
            JWT token string
        """
        if expires_in_hours is None:
            expires_in_hours = current_config.JWT_EXPIRATION_HOURS
        
        payload = {
            'user_id': user_id,
            'username': username,
            'exp': datetime.utcnow() + timedelta(hours=expires_in_hours),
            'iat': datetime.utcnow()
        }
        
        token = jwt.encode(
            payload,
            current_config.JWT_SECRET,
            algorithm=current_config.JWT_ALGORITHM
        )
        
        return token
    
    @staticmethod
    def verify_token(token):
        """
        Verify JWT token.
        
        Args:
            token: JWT token string
            
        Returns:
            Decoded payload if valid, None otherwise
        """
        try:
            payload = jwt.decode(
                token,
                current_config.JWT_SECRET,
                algorithms=[current_config.JWT_ALGORITHM]
            )
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    @staticmethod
    def get_token_from_request():
        """Extract JWT token from request headers."""
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return None
        
        parts = auth_header.split()
        if len(parts) != 2 or parts[0].lower() != 'bearer':
            return None
        
        return parts[1]

def token_required(f):
    """
    Decorator to require JWT token for Flask routes.
    Injects user_id into the route function.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        token = AuthManager.get_token_from_request()
        
        if not token:
            return jsonify({'error': 'Missing token'}), 401
        
        payload = AuthManager.verify_token(token)
        if not payload:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        kwargs['user_id'] = payload.get('user_id')
        return f(*args, **kwargs)
    
    return decorated

class PasswordValidator:
    """Validate password strength."""
    
    MIN_LENGTH = 8
    REQUIRE_UPPER = True
    REQUIRE_LOWER = True
    REQUIRE_DIGIT = True
    REQUIRE_SPECIAL = True
    
    SPECIAL_CHARS = '!@#$%^&*()_+-=[]{}|;:,.<>?'
    
    @classmethod
    def validate(cls, password):
        """
        Validate password strength.
        
        Args:
            password: Password string
            
        Returns:
            (is_valid, error_message)
        """
        if len(password) < cls.MIN_LENGTH:
            return False, f"Password must be at least {cls.MIN_LENGTH} characters"
        
        if cls.REQUIRE_UPPER and not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        
        if cls.REQUIRE_LOWER and not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        
        if cls.REQUIRE_DIGIT and not any(c.isdigit() for c in password):
            return False, "Password must contain at least one digit"
        
        if cls.REQUIRE_SPECIAL and not any(c in cls.SPECIAL_CHARS for c in password):
            return False, f"Password must contain at least one special character: {cls.SPECIAL_CHARS}"
        
        return True, None