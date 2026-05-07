"""
Logging module for AI Plant Doctor.
Provides structured logging with file rotation and multiple handlers.
"""

import logging
import logging.handlers
import os
from config import current_config

class LoggerSetup:
    """Setup logging configuration."""
    
    @staticmethod
    def setup_logger(name=__name__):
        """
        Setup logger with file and console handlers.
        
        Args:
            name: Logger name
            
        Returns:
            Configured logger instance
        """
        # Create logger
        logger = logging.getLogger(name)
        logger.setLevel(getattr(logging, current_config.LOG_LEVEL))
        
        # Create logs directory if it doesn't exist
        log_dir = os.path.dirname(current_config.LOG_FILE)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(getattr(logging, current_config.LOG_LEVEL))
        console_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_format)
        
        # File handler with rotation
        file_handler = logging.handlers.RotatingFileHandler(
            current_config.LOG_FILE,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5
        )
        file_handler.setLevel(getattr(logging, current_config.LOG_LEVEL))
        file_format = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s'
        )
        file_handler.setFormatter(file_format)
        
        # Add handlers
        if not logger.handlers:
            logger.addHandler(console_handler)
            logger.addHandler(file_handler)
        
        return logger

# Create module logger
logger = LoggerSetup.setup_logger(__name__)

def log_prediction(user_id, disease, confidence, severity, processing_time):
    """Log prediction event."""
    logger.info(
        f"Prediction - User: {user_id}, Disease: {disease}, "
        f"Confidence: {confidence:.2%}, Severity: {severity}, Time: {processing_time:.2f}s"
    )

def log_user_action(user_id, action, details=None):
    """Log user action."""
    message = f"User {user_id}: {action}"
    if details:
        message += f" - {details}"
    logger.info(message)

def log_error(error_message, error_type="ERROR", user_id=None):
    """Log error event."""
    if user_id:
        error_message = f"User {user_id}: {error_message}"
    logger.error(f"{error_type} - {error_message}")

def log_warning(warning_message, user_id=None):
    """Log warning event."""
    if user_id:
        warning_message = f"User {user_id}: {warning_message}"
    logger.warning(warning_message)