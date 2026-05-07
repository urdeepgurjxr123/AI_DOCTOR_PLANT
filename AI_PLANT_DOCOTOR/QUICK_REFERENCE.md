# 🚀 AI PLANT DOCTOR - QUICK REFERENCE GUIDE

## ⚡ Quick Start Commands

### Development Environment
```bash
# Clone/Navigate to project
cd AI_Plant_Doctor

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Run Flask API (Terminal 1)
python flask_app.py
# API running at http://localhost:5000

# Run Streamlit UI (Terminal 2)
streamlit run app.py
# UI running at http://localhost:8501

# Run tests
python -m unittest test_utils.py -v
```

### Production Deployment
```bash
# Using Docker Compose
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

---

## 📁 File Location Guide

### 🎯 Main Application Files
| File | Purpose |
|------|---------|
| `app.py` | Streamlit web UI |
| `flask_app.py` | Flask REST API |
| `model.py` | Deep learning model |
| `train.py` | Model training |
| `predict.py` | Inference engine |
| `gradcam.py` | Explainability |

### 🔧 Enterprise Files
| File | Purpose |
|------|---------|
| `config.py` | Configuration |
| `database.py` | ORM models |
| `auth.py` | Authentication |
| `validators.py` | Input validation |
| `logger.py` | Logging |
| `api.py` | API endpoints |

### 📚 Documentation
| File | Content |
|------|---------|
| `README.md` | Basic overview |
| `ADVANCED_README.md` | Advanced features |
| `API_DOCUMENTATION.md` | API reference |
| `INSTALLATION_GUIDE.md` | Setup guide |
| `PROJECT_SUMMARY.md` | Complete summary |

### ⚙️ Configuration
| File | Purpose |
|------|---------|
| `requirements.txt` | Dependencies |
| `.env.example` | Environment template |
| `Dockerfile` | Docker image |
| `docker-compose.yml` | Multi-container setup |

---

## 🔌 API Quick Reference

### Register User
```bash
curl -X POST http://localhost:5000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user",
    "email": "user@example.com",
    "password": "SecurePass123!",
    "full_name": "User Name"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user",
    "password": "SecurePass123!"
  }'
```

### Predict
```bash
curl -X POST http://localhost:5000/api/v1/predict \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@image.jpg"
```

### Get Analytics
```bash
curl -X GET http://localhost:5000/api/v1/analytics \
  -H "Authorization: Bearer YOUR_TOKEN"
```

### Health Check
```bash
curl http://localhost:5000/api/v1/health
```

---

## 🗄️ Database Commands

### Initialize Database
```bash
python -c "from flask_app import create_app; app = create_app(); app.app_context().push()"
```

### View Database (SQLite)
```bash
sqlite3 plant_doctor.db
.tables
.schema users
```

### Reset Database
```bash
rm plant_doctor.db
python flask_app.py
```

---

## 📝 Useful Python Commands

### Check Installed Packages
```bash
pip list
pip show tensorflow
```

### Update Dependencies
```bash
pip install --upgrade -r requirements.txt
```

### Check Python Version
```bash
python --version
```

### Run Syntax Check
```bash
python -m py_compile *.py
```

---

## 🐳 Docker Commands

### Build Image
```bash
docker build -t ai-plant-doctor:latest .
```

### Run Container
```bash
docker run -p 5000:5000 -p 8501:8501 ai-plant-doctor:latest
```

### View Logs
```bash
docker logs container_id
docker logs -f container_id  # Follow logs
```

### Remove Image
```bash
docker rmi ai-plant-doctor:latest
```

### Clean Up
```bash
docker system prune -a
```

---

## 📊 Project Statistics at a Glance

```
📁 Directories
  ├── 15+ Python files
  ├── 5 documentation files
  ├── 4 configuration files
  ├── models/ (for trained models)
  ├── dataset/ (for training data)
  ├── uploads/ (for user uploads)
  └── logs/ (for application logs)

📊 Code Metrics
  ├── ~3000+ lines of code
  ├── 10+ REST API endpoints
  ├── 4 database models
  ├── 8+ unit tests
  ├── 8+ image format support
  └── 38 plant disease classes

🚀 Features
  ├── ML Model (MobileNetV2)
  ├── REST API (Flask)
  ├── Web UI (Streamlit)
  ├── Database (SQLAlchemy)
  ├── Authentication (JWT)
  ├── Validation & Logging
  ├── Docker & Docker Compose
  └── Comprehensive Tests
```

---

## 🔍 Debugging Tips

### Check Model Loading
```python
from predict import load_trained_model
model = load_trained_model()
print(model is not None)
```

### Test Image Processing
```python
from utils import preprocess_image, convert_image_to_rgb
from PIL import Image

img = Image.open('test.jpg')
converted = convert_image_to_rgb(img)
print(converted.mode)
```

### Test Predictions
```python
from predict import load_trained_model, predict_disease

model = load_trained_model()
results = predict_disease('path/to/image.jpg', model)
for r in results:
    print(f"{r['disease']}: {r['confidence']:.2%}")
```

### Check Database
```python
from database import db, User, Prediction
from flask_app import create_app

app = create_app()
with app.app_context():
    users = User.query.all()
    predictions = Prediction.query.all()
    print(f"Users: {len(users)}, Predictions: {len(predictions)}")
```

---

## 🛡️ Security Checklist

- [ ] Change SECRET_KEY in .env
- [ ] Change JWT_SECRET in .env
- [ ] Use HTTPS in production
- [ ] Enable CORS selectively
- [ ] Validate all inputs
- [ ] Hash all passwords
- [ ] Rotate keys periodically
- [ ] Monitor logs
- [ ] Backup database
- [ ] Update dependencies

---

## 📈 Performance Tips

```python
# In config.py for faster inference:
BATCH_SIZE = 16  # Reduce for low-memory systems
IMAGE_SIZE = (224, 224)  # Don't change - model expects this

# For API optimization:
# Enable caching for identical predictions
# Use connection pooling for database
# Implement pagination for list endpoints
```

---

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port 5000 in use | Change port in `flask_app.py` or kill process |
| Model not found | Run `initialize_model.py` or train new model |
| Database error | Delete `.db` file and reinitialize |
| Import errors | Run `pip install -r requirements.txt` |
| RGBA image error | Already fixed - app converts all formats |
| Out of memory | Reduce batch size or image size |

---

## 📞 Getting Help

1. **Check Documentation**
   - README.md - Basic info
   - ADVANCED_README.md - Features
   - API_DOCUMENTATION.md - Endpoints
   - INSTALLATION_GUIDE.md - Setup

2. **Review Code Comments**
   - All functions have docstrings
   - Complex logic is commented
   - Examples provided

3. **Run Tests**
   - `python -m unittest test_utils.py -v`
   - Check test output for clues

4. **Check Logs**
   - `logs/plant_doctor.log`
   - Shows detailed error messages

---

## 🎯 Next Steps

1. ✅ **Setup** - Follow INSTALLATION_GUIDE.md
2. ✅ **Train** - Run `python train.py` with your dataset
3. ✅ **Test** - Try the APIs and UI
4. ✅ **Deploy** - Use Docker for production
5. ✅ **Monitor** - Check logs for issues
6. ✅ **Scale** - Add more instances as needed

---

## 🏆 Success Criteria

- [ ] App starts without errors
- [ ] API responds to health check
- [ ] UI loads in browser
- [ ] Can upload images
- [ ] Predictions return in < 2 seconds
- [ ] Database stores predictions
- [ ] Tests pass
- [ ] Docker image builds
- [ ] Documentation is clear
- [ ] Code is production-ready

---

## 📊 Resource Links

| Resource | URL |
|----------|-----|
| Flask Docs | https://flask.palletsprojects.com/ |
| Streamlit Docs | https://docs.streamlit.io/ |
| TensorFlow Docs | https://www.tensorflow.org/api_docs |
| SQLAlchemy | https://docs.sqlalchemy.org/ |
| Docker Docs | https://docs.docker.com/ |
| JWT Info | https://jwt.io/ |

---

## 🎓 Learning Path

1. **Beginner** - Read README.md, run in development mode
2. **Intermediate** - Study ADVANCED_README.md, modify code
3. **Advanced** - Deploy with Docker, customize API
4. **Expert** - Scale architecture, optimize performance

---

**Version**: 2.0.0  
**Last Updated**: May 7, 2026  
**Status**: Production Ready ✅  

---

Made with ❤️ for AI Engineers