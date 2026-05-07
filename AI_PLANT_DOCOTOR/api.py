"""
Flask REST API for AI Plant Doctor.
Provides endpoints for predictions, user management, and feedback.
"""

from flask import Blueprint, request, jsonify
from flask_cors import CORS
from functools import wraps
import time
import os
from datetime import datetime

from predict import load_trained_model, predict_disease
from database import db, User, Prediction, Feedback, ModelMetrics
from auth import AuthManager, token_required, PasswordValidator
from validators import ImageValidator, UserValidator, PredictionValidator
from logger import logger, log_prediction, log_user_action, log_error
from utils import convert_image_to_rgb
from PIL import Image

# Create blueprints
api_bp = Blueprint('api', __name__, url_prefix='/api/v1')
auth_bp = Blueprint('auth', __name__, url_prefix='/api/v1/auth')

# Load model globally
try:
    model = load_trained_model()
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    model = None

# ==================== AUTH ENDPOINTS ====================

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate input
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name', '')
        
        # Validate fields
        is_valid, error = UserValidator.validate_username(username)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        is_valid, error = UserValidator.validate_email(email)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        is_valid, error = PasswordValidator.validate(password)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        is_valid, error = UserValidator.validate_full_name(full_name)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # Create user
        user = User(username=username, email=email, full_name=full_name)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        log_user_action(user.id, 'registered')
        
        return jsonify({
            'message': 'User registered successfully',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        logger.error(f"Registration error: {e}")
        db.session.rollback()
        return jsonify({'error': 'Registration failed'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user and return JWT token."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        # Find user
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            log_error(f"Failed login attempt for {username}", "AUTH_FAIL")
            return jsonify({'error': 'Invalid credentials'}), 401
        
        if not user.is_active:
            return jsonify({'error': 'User account is inactive'}), 401
        
        # Generate token
        token = AuthManager.generate_token(user.id, user.username)
        
        log_user_action(user.id, 'logged in')
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        logger.error(f"Login error: {e}")
        return jsonify({'error': 'Login failed'}), 500

# ==================== PREDICTION ENDPOINTS ====================

@api_bp.route('/predict', methods=['POST'])
@token_required
def predict(user_id=None):
    """Predict disease from uploaded image."""
    try:
        if not model:
            return jsonify({'error': 'Model not available'}), 503
        
        # Validate request
        is_valid, error = PredictionValidator.validate_prediction_request(request.files)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        file = request.files['file']
        start_time = time.time()
        
        # Save image
        os.makedirs('temp_uploads', exist_ok=True)
        filename = f"temp_{int(time.time())}_{file.filename}"
        filepath = os.path.join('temp_uploads', filename)
        
        image = Image.open(file.stream)
        image_rgb = convert_image_to_rgb(image)
        image_rgb.save(filepath, 'JPEG')
        
        # Predict
        results = predict_disease(filepath, model)
        processing_time = time.time() - start_time
        
        # Save to database
        top_result = results[0]
        prediction = Prediction(
            user_id=user_id,
            image_filename=filename,
            image_path=filepath,
            top_prediction=top_result['disease'],
            top_confidence=top_result['confidence'],
            severity=top_result['severity'],
            processing_time=processing_time
        )
        prediction.set_predictions([{
            'disease': r['disease'],
            'confidence': float(r['confidence']),
            'severity': r['severity']
        } for r in results])
        
        db.session.add(prediction)
        db.session.commit()
        
        log_prediction(user_id, top_result['disease'], top_result['confidence'], 
                      top_result['severity'], processing_time)
        
        return jsonify({
            'prediction_id': prediction.id,
            'results': results,
            'processing_time': processing_time
        }), 200
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return jsonify({'error': 'Prediction failed'}), 500

@api_bp.route('/prediction/<int:prediction_id>', methods=['GET'])
@token_required
def get_prediction(prediction_id, user_id=None):
    """Get prediction details."""
    try:
        prediction = Prediction.query.get(prediction_id)
        
        if not prediction:
            return jsonify({'error': 'Prediction not found'}), 404
        
        if prediction.user_id and prediction.user_id != user_id:
            return jsonify({'error': 'Unauthorized'}), 403
        
        return jsonify(prediction.to_dict()), 200
        
    except Exception as e:
        logger.error(f"Get prediction error: {e}")
        return jsonify({'error': 'Failed to retrieve prediction'}), 500

# ==================== FEEDBACK ENDPOINTS ====================

@api_bp.route('/feedback', methods=['POST'])
@token_required
def submit_feedback(user_id=None):
    """Submit feedback on prediction."""
    try:
        data = request.get_json()
        
        # Validate request
        is_valid, error = PredictionValidator.validate_feedback_request(data)
        if not is_valid:
            return jsonify({'error': error}), 400
        
        prediction_id = data.get('prediction_id')
        prediction = Prediction.query.get(prediction_id)
        
        if not prediction:
            return jsonify({'error': 'Prediction not found'}), 404
        
        # Create feedback
        feedback = Feedback(
            user_id=user_id,
            prediction_id=prediction_id,
            is_correct=data.get('is_correct'),
            correct_disease=data.get('correct_disease'),
            comments=data.get('comments'),
            rating=data.get('rating')
        )
        
        db.session.add(feedback)
        db.session.commit()
        
        log_user_action(user_id, 'submitted feedback', f"Prediction {prediction_id}")
        
        return jsonify({
            'message': 'Feedback submitted successfully',
            'feedback': feedback.to_dict()
        }), 201
        
    except Exception as e:
        logger.error(f"Feedback error: {e}")
        db.session.rollback()
        return jsonify({'error': 'Feedback submission failed'}), 500

# ==================== ANALYTICS ENDPOINTS ====================

@api_bp.route('/analytics', methods=['GET'])
@token_required
def get_analytics(user_id=None):
    """Get user analytics."""
    try:
        user_predictions = Prediction.query.filter_by(user_id=user_id).all()
        
        total_predictions = len(user_predictions)
        
        # Calculate statistics
        severity_counts = {'mild': 0, 'medium': 0, 'severe': 0}
        avg_confidence = 0
        
        if total_predictions > 0:
            for pred in user_predictions:
                severity_counts[pred.severity.lower()] += 1
                avg_confidence += pred.top_confidence
            
            avg_confidence /= total_predictions
        
        return jsonify({
            'total_predictions': total_predictions,
            'severity_distribution': severity_counts,
            'average_confidence': avg_confidence
        }), 200
        
    except Exception as e:
        logger.error(f"Analytics error: {e}")
        return jsonify({'error': 'Failed to retrieve analytics'}), 500

# ==================== HEALTH CHECK ====================

@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.utcnow().isoformat()
    }), 200