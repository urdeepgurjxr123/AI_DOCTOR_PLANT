# AI Plant Doctor - Advanced Project Structure

## 🌟 What's New in Advanced Version

### ✅ Enterprise Architecture
- **Config Management** - Environment-based configuration (dev/prod/test)
- **Database Layer** - SQLAlchemy ORM with 4 core tables (Users, Predictions, Feedback, Metrics)
- **Authentication** - JWT token-based auth with role support
- **Input Validation** - Comprehensive validators for images, users, and API requests
- **Logging System** - Structured logging with file rotation and multiple handlers

### ✅ REST API Backend
- **Flask Framework** - Production-ready REST API
- **Authentication Endpoints** - Register, Login with JWT tokens
- **Prediction Endpoints** - API-based predictions with history tracking
- **Feedback Endpoints** - Collect and store user feedback
- **Analytics Endpoints** - User prediction statistics and analytics
- **CORS Support** - Cross-origin resource sharing enabled

### ✅ Database Models
1. **User** - User accounts with password hashing
2. **Prediction** - Prediction history with metadata
3. **Feedback** - User feedback on predictions for model improvement
4. **ModelMetrics** - Model performance tracking

### ✅ Production Deployment
- **Docker** - Containerized deployment
- **Docker Compose** - Multi-service orchestration
- **Environment Configuration** - .env file support

### ✅ Testing & Quality
- **Unit Tests** - Comprehensive test suite
- **Input Validation** - SQL injection, file upload, format protection
- **Error Handling** - Graceful error responses

### ✅ Advanced Features
- **Multi-Image Format Support** - JPEG, PNG, GIF, BMP, WebP, TIFF, ICO
- **All Image Modes** - RGBA, LA, P, CMYK, Binary, Grayscale
- **Prediction History** - Track all user predictions with timestamps
- **Analytics Dashboard** - User statistics and insights
- **Feedback System** - Crowdsourced model improvement
- **Model Versioning** - Track model performance metrics

## 📊 Project Structure

```
AI_Plant_Doctor/
│
├── app.py                    # Streamlit frontend (Advanced UI)
├── flask_app.py              # Flask REST API server
├── model.py                  # CNN model (MobileNetV2)
├── train.py                  # Training pipeline
├── predict.py                # Inference logic
├── utils.py                  # Utility functions
├── gradcam.py                # Explainability (Grad-CAM)
│
├── config.py                 # Configuration management ⭐ NEW
├── database.py               # SQLAlchemy models ⭐ NEW
├── auth.py                   # Authentication & JWT ⭐ NEW
├── validators.py             # Input validation ⭐ NEW
├── logger.py                 # Logging system ⭐ NEW
├── api.py                    # Flask REST API ⭐ NEW
│
├── models/
│     └── best_model.h5
│
├── dataset/
│     ├── train/
│     ├── test/
│
├── logs/                     # Application logs (auto-created)
├── uploads/                  # User uploads (auto-created)
│
├── test_utils.py             # Unit tests ⭐ NEW
├── requirements.txt
├── .env.example              # Environment variables template ⭐ NEW
├── Dockerfile                # Docker containerization ⭐ NEW
├── docker-compose.yml        # Multi-container setup ⭐ NEW
└── README.md
```

## 🚀 Running Advanced Version

### Option 1: Development Mode
```bash
# Install dependencies
pip install -r requirements.txt

# Copy .env
cp .env.example .env

# Initialize database
python -c "from flask_app import create_app; create_app()"

# Run Flask API
python flask_app.py

# In another terminal, run Streamlit
streamlit run app.py
```

### Option 2: Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Flask API: http://localhost:5000
# Streamlit UI: http://localhost:8502
```

## 🔌 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get JWT token

### Predictions
- `POST /api/v1/predict` - Upload image and get prediction
- `GET /api/v1/prediction/<id>` - Get prediction details

### Feedback
- `POST /api/v1/feedback` - Submit feedback on prediction

### Analytics
- `GET /api/v1/analytics` - Get user statistics

### Health
- `GET /api/v1/health` - Health check

## 🧪 Running Tests

```bash
python -m unittest test_utils.py -v
```

## 📝 Features Summary

| Feature | Status |
|---------|--------|
| Image Upload (All Formats) | ✅ |
| Disease Detection | ✅ |
| Severity Classification | ✅ |
| Treatment Recommendations | ✅ |
| Grad-CAM Visualization | ✅ |
| User Authentication | ✅ |
| Prediction History | ✅ |
| Feedback Collection | ✅ |
| Analytics Dashboard | ✅ |
| REST API | ✅ |
| Database Layer | ✅ |
| Logging System | ✅ |
| Docker Deployment | ✅ |
| Unit Tests | ✅ |

## 🎯 Next Steps

1. **Train Model** - Run `python train.py` with your dataset
2. **Configure Environment** - Edit `.env` file
3. **Run Application** - Use Docker Compose for deployment
4. **Test API** - Use Postman or curl for testing
5. **Monitor Logs** - Check `logs/plant_doctor.log`

## 📊 Database Schema

### Users Table
- id, username, email, password_hash, full_name, created_at, is_active

### Predictions Table
- id, user_id, image_path, top_prediction, confidence, severity, all_predictions (JSON), created_at

### Feedback Table
- id, user_id, prediction_id, is_correct, correct_disease, comments, rating

### ModelMetrics Table
- id, model_version, accuracy, precision, recall, f1_score

## 🔐 Security Features

- Password hashing with werkzeug
- JWT token-based authentication
- Input validation and sanitization
- CORS protection
- File upload validation
- SQL injection prevention
- Rate limiting ready

## 📈 Scalability

- **Database**: SQLite (can upgrade to PostgreSQL)
- **API**: Flask with WSGI server (use Gunicorn in production)
- **Frontend**: Streamlit (can migrate to React/Vue)
- **Caching**: Ready for Redis integration
- **Load Balancing**: Docker ready for Kubernetes

---

**Version**: 2.0.0  
**Status**: Production Ready  
**Last Updated**: 2026-05-07