# AI Plant Doctor - Installation & Deployment Guide

## 📋 Table of Contents
1. [Prerequisites](#prerequisites)
2. [Development Setup](#development-setup)
3. [Production Setup](#production-setup)
4. [Docker Deployment](#docker-deployment)
5. [Troubleshooting](#troubleshooting)

---

## Prerequisites

- Python 3.10+
- pip (Python package manager)
- Docker & Docker Compose (for containerized deployment)
- Git

### System Requirements
- RAM: 4GB minimum (8GB recommended)
- Storage: 2GB for models and data
- GPU: Optional (NVIDIA GPU for faster training)

---

## Development Setup

### 1. Clone Repository
```bash
cd /path/to/projects
git clone <repository-url>
cd AI_Plant_Doctor
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 5. Initialize Database
```bash
python -c "from flask_app import create_app; create_app().app_context().push(); from database import init_db; init_db(create_app())"
```

### 6. Download/Prepare Dataset
```bash
# Create directories
mkdir -p dataset/train dataset/test

# Download PlantVillage dataset or use your own
# Place images in appropriate class folders
```

### 7. Train Model (Optional)
```bash
python train.py
```

### 8. Run Flask API (Terminal 1)
```bash
python flask_app.py
# API available at http://localhost:5000
```

### 9. Run Streamlit UI (Terminal 2)
```bash
streamlit run app.py
# UI available at http://localhost:8501
```

---

## Production Setup

### 1. Install Gunicorn
```bash
pip install gunicorn
```

### 2. Create `.env` for Production
```bash
FLASK_ENV=production
DEBUG=False
SECRET_KEY=<generate-strong-secret-key>
JWT_SECRET=<generate-strong-jwt-secret>
DATABASE_URL=postgresql://<user>:<password>@<host>:<port>/<dbname>
LOG_LEVEL=INFO
```

### 3. Run with Gunicorn
```bash
gunicorn -w 4 -b 0.0.0.0:5000 flask_app:create_app()
```

### 4. Setup Reverse Proxy (Nginx)
```nginx
upstream flask_app {
    server 127.0.0.1:5000;
}

server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://flask_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 5. Setup SSL (Let's Encrypt)
```bash
sudo certbot certonly --standalone -d your-domain.com
# Configure in Nginx
```

### 6. Setup Systemd Service (Linux)
Create `/etc/systemd/system/plant-doctor.service`:
```ini
[Unit]
Description=AI Plant Doctor API
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/opt/plant-doctor
Environment="PATH=/opt/plant-doctor/venv/bin"
ExecStart=/opt/plant-doctor/venv/bin/gunicorn -w 4 flask_app:create_app()
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable plant-doctor
sudo systemctl start plant-doctor
```

---

## Docker Deployment

### 1. Build Docker Image
```bash
docker build -t ai-plant-doctor:latest .
```

### 2. Run with Docker Compose
```bash
docker-compose up -d
```

### 3. Check Services
```bash
docker-compose ps
docker-compose logs -f
```

### 4. Environment Variables in Docker
Create `.env` file (docker-compose reads it automatically)

### 5. Production Docker Setup
```bash
# Build optimized image
docker build --build-arg ENVIRONMENT=production -t ai-plant-doctor:prod .

# Run with specific network
docker network create plant-doctor-net
docker run -d \
  --name plant-doctor-api \
  --network plant-doctor-net \
  -p 5000:5000 \
  --env-file .env \
  ai-plant-doctor:prod
```

### 6. Docker Compose with PostgreSQL
```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: plant_doctor
      POSTGRES_PASSWORD: secure_password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  api:
    build: .
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://postgres:secure_password@db:5432/plant_doctor
    depends_on:
      - db

volumes:
  postgres_data:
```

---

## Database Setup

### SQLite (Default)
- Automatically created on first run
- Location: `plant_doctor.db`

### PostgreSQL (Production)
```bash
# Install PostgreSQL
sudo apt-get install postgresql postgresql-contrib

# Create database
createdb plant_doctor

# Configure connection
DATABASE_URL=postgresql://user:password@localhost:5432/plant_doctor
```

### Database Migrations
```bash
# Create migration
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

---

## Running Tests

### Unit Tests
```bash
python -m unittest test_utils.py -v
```

### API Tests (with Postman/Insomnia)
Import `API_DOCUMENTATION.md` endpoints

### Load Testing
```bash
# Using Apache Bench
ab -n 1000 -c 10 http://localhost:5000/api/v1/health

# Using wrk
wrk -t4 -c100 -d30s http://localhost:5000/api/v1/health
```

---

## Monitoring & Logging

### View Logs
```bash
tail -f logs/plant_doctor.log
```

### Rotate Logs
Automatically done with RotatingFileHandler (10MB per file, 5 backups)

### Monitor Services
```bash
# Check Flask API
curl http://localhost:5000/api/v1/health

# Check Streamlit
curl http://localhost:8501
```

---

## Backup & Recovery

### Backup Database
```bash
# SQLite
cp plant_doctor.db plant_doctor.db.backup

# PostgreSQL
pg_dump plant_doctor > backup.sql
```

### Restore Database
```bash
# SQLite
cp plant_doctor.db.backup plant_doctor.db

# PostgreSQL
psql plant_doctor < backup.sql
```

### Backup Models
```bash
tar -czf models_backup.tar.gz models/
```

---

## Performance Optimization

### 1. Enable Caching
```python
from flask_caching import Cache
cache = Cache(app, config={'CACHE_TYPE': 'simple'})
```

### 2. Database Optimization
- Create indexes on frequently queried columns
- Use connection pooling with SQLAlchemy

### 3. API Optimization
- Enable gzip compression
- Implement pagination for list endpoints
- Cache predictions for identical images

### 4. Model Optimization
- Quantize model for faster inference
- Use TensorFlow Lite for mobile
- Implement batch prediction

---

## Scaling

### Horizontal Scaling
- Run multiple API instances behind load balancer
- Use managed database (RDS, Cloud SQL)
- Store uploads in S3/Cloud Storage

### Vertical Scaling
- Upgrade server hardware
- Use GPU instances for faster inference
- Increase Gunicorn worker processes

### Kubernetes Deployment
```bash
# Create deployment
kubectl create deployment plant-doctor --image=ai-plant-doctor:latest

# Expose service
kubectl expose deployment plant-doctor --type=LoadBalancer --port=80 --target-port=5000

# Scale
kubectl scale deployment plant-doctor --replicas=3
```

---

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 5000
lsof -i :5000
# Kill process
kill -9 <PID>
```

### Module Import Errors
```bash
# Reinstall requirements
pip install --force-reinstall -r requirements.txt

# Check Python path
python -c "import sys; print(sys.path)"
```

### Database Connection Error
```bash
# Check database file exists
ls -la plant_doctor.db

# Reinitialize database
rm plant_doctor.db
python -c "from flask_app import create_app; create_app()"
```

### Model Not Found
```bash
# Check model path
ls -la models/best_model.h5

# Ensure path in config.py is correct
# Run train.py to create model
```

### Memory Issues
```bash
# Monitor memory usage
python -m memory_profiler train.py

# Reduce batch size in config.py
BATCH_SIZE = 16  # Reduce from 32
```

---

## Security Checklist

- [ ] Set strong SECRET_KEY and JWT_SECRET
- [ ] Use HTTPS in production
- [ ] Enable CORS selectively
- [ ] Implement rate limiting
- [ ] Validate all user inputs
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Monitor logs for suspicious activity
- [ ] Backup sensitive data
- [ ] Test password strength requirements

---

## Support & Resources

- **Documentation**: See `ADVANCED_README.md` and `API_DOCUMENTATION.md`
- **Issues**: Check GitHub issues or create new one
- **Discussions**: Start discussion on GitHub
- **Email**: support@plantdoctor.ai

---

**Last Updated:** 2026-05-07