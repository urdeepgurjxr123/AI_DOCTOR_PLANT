"""
Configuration management for AI Plant Doctor.
Handles environment variables, app settings, and constants.
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration."""
    
    # App Settings
    APP_NAME = "AI Plant Doctor"
    APP_VERSION = "2.0.0"
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///plant_doctor.db')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Model Settings
    MODEL_PATH = os.getenv('MODEL_PATH', 'models/best_model.h5')
    IMAGE_SIZE = (224, 224)
    BATCH_SIZE = 32
    
    # Upload Settings
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'bmp', 'webp', 'tiff', 'ico'}
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads/')
    
    # Prediction Settings
    CONFIDENCE_THRESHOLD = 0.5
    TOP_PREDICTIONS = 3
    
    # Severity Levels
    SEVERITY_LEVELS = {
        'mild': {'threshold_min': 0.85, 'color': 'green'},
        'medium': {'threshold_min': 0.6, 'threshold_max': 0.85, 'color': 'yellow'},
        'severe': {'threshold_max': 0.6, 'color': 'red'}
    }
    
    # API Settings
    API_TIMEOUT = 30
    API_RATE_LIMIT = "100/hour"
    
    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/plant_doctor.log')
    
    # JWT Settings
    JWT_SECRET = os.getenv('JWT_SECRET', 'jwt-secret-key')
    JWT_ALGORITHM = 'HS256'
    JWT_EXPIRATION_HOURS = 24

class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    DATABASE_URL = 'sqlite:///test_plant_doctor.db'
    SQLALCHEMY_DATABASE_URI = DATABASE_URL

def get_config():
    """Get configuration based on environment."""
    env = os.getenv('FLASK_ENV', 'development')
    
    if env == 'production':
        return ProductionConfig
    elif env == 'testing':
        return TestingConfig
    else:
        return DevelopmentConfig

# Current configuration
current_config = get_config()