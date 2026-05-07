"""
Unit tests for AI Plant Doctor.
Tests for model, validation, and utility functions.
"""

import unittest
import os
import sys
from io import BytesIO
from PIL import Image

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from utils import convert_image_to_rgb, get_class_names, get_severity
from validators import ImageValidator, UserValidator, PasswordValidator
from auth import PasswordValidator as AuthPasswordValidator

class TestImageConversion(unittest.TestCase):
    """Test image conversion functions."""
    
    def test_rgb_image_passthrough(self):
        """Test RGB image is returned as-is."""
        img = Image.new('RGB', (100, 100))
        result = convert_image_to_rgb(img)
        self.assertEqual(result.mode, 'RGB')
    
    def test_rgba_to_rgb(self):
        """Test RGBA image is converted to RGB."""
        img = Image.new('RGBA', (100, 100))
        result = convert_image_to_rgb(img)
        self.assertEqual(result.mode, 'RGB')
    
    def test_grayscale_to_rgb(self):
        """Test grayscale image is converted to RGB."""
        img = Image.new('L', (100, 100))
        result = convert_image_to_rgb(img)
        self.assertEqual(result.mode, 'RGB')
    
    def test_palette_to_rgb(self):
        """Test palette mode image is converted to RGB."""
        img = Image.new('P', (100, 100))
        result = convert_image_to_rgb(img)
        self.assertEqual(result.mode, 'RGB')

class TestSeverityClassification(unittest.TestCase):
    """Test severity classification."""
    
    def test_mild_severity(self):
        """Test mild severity classification."""
        severity, color = get_severity(0.9)
        self.assertEqual(severity, 'Mild')
        self.assertEqual(color, 'green')
    
    def test_medium_severity(self):
        """Test medium severity classification."""
        severity, color = get_severity(0.75)
        self.assertEqual(severity, 'Medium')
        self.assertEqual(color, 'yellow')
    
    def test_severe_severity(self):
        """Test severe severity classification."""
        severity, color = get_severity(0.5)
        self.assertEqual(severity, 'Severe')
        self.assertEqual(color, 'red')

class TestUserValidation(unittest.TestCase):
    """Test user input validation."""
    
    def test_valid_username(self):
        """Test valid username."""
        is_valid, error = UserValidator.validate_username('user_123')
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_short_username(self):
        """Test username too short."""
        is_valid, error = UserValidator.validate_username('ab')
        self.assertFalse(is_valid)
    
    def test_valid_email(self):
        """Test valid email."""
        is_valid, error = UserValidator.validate_email('user@example.com')
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_invalid_email(self):
        """Test invalid email."""
        is_valid, error = UserValidator.validate_email('not-an-email')
        self.assertFalse(is_valid)

class TestPasswordValidation(unittest.TestCase):
    """Test password validation."""
    
    def test_valid_password(self):
        """Test valid strong password."""
        is_valid, error = AuthPasswordValidator.validate('SecurePass123!')
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_short_password(self):
        """Test password too short."""
        is_valid, error = AuthPasswordValidator.validate('Pass1!')
        self.assertFalse(is_valid)
    
    def test_no_uppercase(self):
        """Test password without uppercase."""
        is_valid, error = AuthPasswordValidator.validate('password123!')
        self.assertFalse(is_valid)
    
    def test_no_digit(self):
        """Test password without digit."""
        is_valid, error = AuthPasswordValidator.validate('SecurePassword!')
        self.assertFalse(is_valid)

class TestClassNames(unittest.TestCase):
    """Test class names retrieval."""
    
    def test_get_class_names(self):
        """Test getting class names."""
        classes = get_class_names()
        self.assertIsInstance(classes, list)
        self.assertGreater(len(classes), 0)
        self.assertIn('Apple___healthy', classes)

if __name__ == '__main__':
    unittest.main()