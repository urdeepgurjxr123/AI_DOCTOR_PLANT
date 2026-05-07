"""
Input validation module for AI Plant Doctor.
Validates user inputs, files, and API requests.
"""

import os
from config import current_config

class ImageValidator:
    """Validate image uploads."""
    
    @staticmethod
    def validate_file_size(file):
        """
        Check if file size is within limits.
        
        Args:
            file: File object
            
        Returns:
            (is_valid, error_message)
        """
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)
        
        if file_size > current_config.MAX_FILE_SIZE:
            return False, f"File size exceeds {current_config.MAX_FILE_SIZE / (1024*1024)}MB limit"
        
        return True, None
    
    @staticmethod
    def validate_file_extension(filename):
        """
        Check if file extension is allowed.
        
        Args:
            filename: Filename string
            
        Returns:
            (is_valid, error_message)
        """
        if not filename:
            return False, "Filename is required"
        
        ext = filename.rsplit('.', 1)[1].lower() if '.' in filename else ''
        
        if ext not in current_config.ALLOWED_EXTENSIONS:
            allowed = ', '.join(current_config.ALLOWED_EXTENSIONS)
            return False, f"File type not allowed. Allowed types: {allowed}"
        
        return True, None
    
    @staticmethod
    def validate_image(file):
        """
        Comprehensive image validation.
        
        Args:
            file: File object
            
        Returns:
            (is_valid, error_message)
        """
        # Check filename
        is_valid, error = ImageValidator.validate_file_extension(file.filename)
        if not is_valid:
            return is_valid, error
        
        # Check file size
        is_valid, error = ImageValidator.validate_file_size(file)
        if not is_valid:
            return is_valid, error
        
        # Try to open as image
        try:
            from PIL import Image
            file.seek(0)
            img = Image.open(file)
            img.verify()
            file.seek(0)
            return True, None
        except Exception as e:
            return False, f"Invalid image file: {str(e)}"

class UserValidator:
    """Validate user data."""
    
    @staticmethod
    def validate_username(username):
        """
        Validate username format.
        
        Args:
            username: Username string
            
        Returns:
            (is_valid, error_message)
        """
        if not username:
            return False, "Username is required"
        
        if len(username) < 3:
            return False, "Username must be at least 3 characters"
        
        if len(username) > 80:
            return False, "Username must be at most 80 characters"
        
        if not username.replace('_', '').replace('-', '').isalnum():
            return False, "Username can only contain letters, numbers, _, and -"
        
        return True, None
    
    @staticmethod
    def validate_email(email):
        """
        Validate email format.
        
        Args:
            email: Email string
            
        Returns:
            (is_valid, error_message)
        """
        import re
        
        if not email:
            return False, "Email is required"
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(pattern, email):
            return False, "Invalid email format"
        
        return True, None
    
    @staticmethod
    def validate_full_name(full_name):
        """
        Validate full name.
        
        Args:
            full_name: Full name string
            
        Returns:
            (is_valid, error_message)
        """
        if not full_name:
            return True, None  # Optional field
        
        if len(full_name) > 120:
            return False, "Full name must be at most 120 characters"
        
        return True, None

class PredictionValidator:
    """Validate prediction requests."""
    
    @staticmethod
    def validate_prediction_request(data):
        """
        Validate prediction API request.
        
        Args:
            data: Request data dictionary
            
        Returns:
            (is_valid, error_message)
        """
        if not data:
            return False, "Request data is required"
        
        if 'file' not in data:
            return False, "Image file is required"
        
        file = data['file']
        
        # Validate image
        is_valid, error = ImageValidator.validate_image(file)
        if not is_valid:
            return is_valid, error
        
        return True, None
    
    @staticmethod
    def validate_feedback_request(data):
        """
        Validate feedback request.
        
        Args:
            data: Request data dictionary
            
        Returns:
            (is_valid, error_message)
        """
        if not data:
            return False, "Request data is required"
        
        if 'prediction_id' not in data:
            return False, "Prediction ID is required"
        
        try:
            prediction_id = int(data['prediction_id'])
        except (ValueError, TypeError):
            return False, "Prediction ID must be an integer"
        
        # Validate rating if provided
        if 'rating' in data:
            try:
                rating = int(data['rating'])
                if not (1 <= rating <= 5):
                    return False, "Rating must be between 1 and 5"
            except (ValueError, TypeError):
                return False, "Rating must be an integer"
        
        return True, None