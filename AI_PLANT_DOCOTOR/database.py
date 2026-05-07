"""
Database models and initialization for AI Plant Doctor.
Uses SQLAlchemy for ORM and SQLite as default database.
"""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import json

db = SQLAlchemy()

class User(db.Model):
    """User model for authentication."""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    predictions = db.relationship('Prediction', backref='user', lazy=True, cascade='all, delete-orphan')
    feedback = db.relationship('Feedback', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password."""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if password matches hash."""
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active
        }

class Prediction(db.Model):
    """Model to store prediction history."""
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    image_filename = db.Column(db.String(255), nullable=False)
    image_path = db.Column(db.String(500), nullable=False)
    
    # Prediction results
    top_prediction = db.Column(db.String(255), nullable=False)
    top_confidence = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    
    # All top-3 predictions (stored as JSON)
    all_predictions = db.Column(db.Text)  # JSON string
    
    # Metadata
    model_version = db.Column(db.String(50), default='v1.0')
    processing_time = db.Column(db.Float)  # in seconds
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    feedback = db.relationship('Feedback', backref='prediction', lazy=True, cascade='all, delete-orphan')
    
    def set_predictions(self, predictions_list):
        """Store predictions as JSON."""
        self.all_predictions = json.dumps(predictions_list)
    
    def get_predictions(self):
        """Retrieve predictions from JSON."""
        if self.all_predictions:
            return json.loads(self.all_predictions)
        return []
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'image_filename': self.image_filename,
            'top_prediction': self.top_prediction,
            'top_confidence': float(self.top_confidence),
            'severity': self.severity,
            'all_predictions': self.get_predictions(),
            'model_version': self.model_version,
            'processing_time': self.processing_time,
            'created_at': self.created_at.isoformat()
        }

class Feedback(db.Model):
    """Model to store user feedback on predictions."""
    __tablename__ = 'feedback'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True, index=True)
    prediction_id = db.Column(db.Integer, db.ForeignKey('predictions.id'), nullable=False, index=True)
    
    # Feedback
    is_correct = db.Column(db.Boolean, nullable=True)  # True/False/None (not sure)
    correct_disease = db.Column(db.String(255))
    comments = db.Column(db.Text)
    rating = db.Column(db.Integer)  # 1-5 star rating
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'prediction_id': self.prediction_id,
            'is_correct': self.is_correct,
            'correct_disease': self.correct_disease,
            'comments': self.comments,
            'rating': self.rating,
            'created_at': self.created_at.isoformat()
        }

class ModelMetrics(db.Model):
    """Model to track model performance metrics."""
    __tablename__ = 'model_metrics'
    
    id = db.Column(db.Integer, primary_key=True)
    model_version = db.Column(db.String(50), unique=True, nullable=False, index=True)
    
    # Metrics
    accuracy = db.Column(db.Float)
    precision = db.Column(db.Float)
    recall = db.Column(db.Float)
    f1_score = db.Column(db.Float)
    
    # Metadata
    total_predictions = db.Column(db.Integer, default=0)
    correct_predictions = db.Column(db.Integer, default=0)
    training_date = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'model_version': self.model_version,
            'accuracy': self.accuracy,
            'precision': self.precision,
            'recall': self.recall,
            'f1_score': self.f1_score,
            'total_predictions': self.total_predictions,
            'correct_predictions': self.correct_predictions,
            'training_date': self.training_date.isoformat()
        }

def init_db(app):
    """Initialize database with Flask app."""
    db.init_app(app)
    with app.app_context():
        db.create_all()