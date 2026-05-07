# AI Plant Doctor - API Documentation

## Base URL
```
http://localhost:5000/api/v1
```

## Authentication
All protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Authentication Endpoints

### Register User
**POST** `/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "full_name": "John Doe"
}
```

**Password Requirements:**
- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character (!@#$%^&*()_+...)

**Response (201 Created):**
```json
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe",
    "created_at": "2026-05-07T10:00:00",
    "is_active": true
  }
}
```

**Error Responses:**
```json
{
  "error": "Username already exists"
}
```

---

### Login User
**POST** `/auth/login`

Authenticate user and get JWT token.

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "SecurePass123!"
}
```

**Response (200 OK):**
```json
{
  "message": "Login successful",
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "full_name": "John Doe",
    "created_at": "2026-05-07T10:00:00",
    "is_active": true
  }
}
```

**Error Responses:**
```json
{
  "error": "Invalid credentials"
}
```

---

## Prediction Endpoints

### Make Prediction
**POST** `/predict`

Upload an image and get disease prediction.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Request:**
- File parameter: `file` (image file)
- Supported formats: JPEG, PNG, GIF, BMP, WebP, TIFF, ICO

**Response (200 OK):**
```json
{
  "prediction_id": 42,
  "results": [
    {
      "disease": "Tomato___Late_blight",
      "confidence": 0.92,
      "severity": "Mild",
      "severity_color": "green",
      "treatment": {
        "organic": "Remove infected leaves. Use neem oil.",
        "chemical": "Use copper fungicide."
      }
    },
    {
      "disease": "Tomato___Early_blight",
      "confidence": 0.05,
      "severity": "Mild",
      "severity_color": "green",
      "treatment": {...}
    },
    {
      "disease": "Tomato___healthy",
      "confidence": 0.03,
      "severity": "Mild",
      "severity_color": "green",
      "treatment": {...}
    }
  ],
  "processing_time": 1.23
}
```

**Error Responses:**
```json
{
  "error": "Image file is required"
}
```

---

### Get Prediction Details
**GET** `/prediction/<prediction_id>`

Retrieve details of a specific prediction.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "id": 42,
  "user_id": 1,
  "image_filename": "temp_1715075000_leaf.jpg",
  "top_prediction": "Tomato___Late_blight",
  "top_confidence": 0.92,
  "severity": "Mild",
  "all_predictions": [
    {
      "disease": "Tomato___Late_blight",
      "confidence": 0.92,
      "severity": "Mild"
    },
    {
      "disease": "Tomato___Early_blight",
      "confidence": 0.05,
      "severity": "Mild"
    }
  ],
  "model_version": "v1.0",
  "processing_time": 1.23,
  "created_at": "2026-05-07T10:30:00"
}
```

**Error Responses:**
```json
{
  "error": "Prediction not found"
}
```

---

## Feedback Endpoints

### Submit Feedback
**POST** `/feedback`

Provide feedback on a prediction to help improve the model.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request Body:**
```json
{
  "prediction_id": 42,
  "is_correct": true,
  "correct_disease": "Tomato___Late_blight",
  "comments": "The prediction was accurate",
  "rating": 5
}
```

**Parameters:**
- `prediction_id` (required): ID of the prediction
- `is_correct` (optional): true/false/null
- `correct_disease` (optional): The correct disease if prediction was wrong
- `comments` (optional): Detailed feedback
- `rating` (optional): 1-5 star rating

**Response (201 Created):**
```json
{
  "message": "Feedback submitted successfully",
  "feedback": {
    "id": 15,
    "prediction_id": 42,
    "is_correct": true,
    "correct_disease": "Tomato___Late_blight",
    "comments": "The prediction was accurate",
    "rating": 5,
    "created_at": "2026-05-07T10:35:00"
  }
}
```

---

## Analytics Endpoints

### Get User Analytics
**GET** `/analytics`

Get prediction statistics for the logged-in user.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
{
  "total_predictions": 25,
  "severity_distribution": {
    "mild": 15,
    "medium": 7,
    "severe": 3
  },
  "average_confidence": 0.87
}
```

---

## Health Check Endpoint

### Health Check
**GET** `/health`

Check API and model status.

**Response (200 OK):**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "timestamp": "2026-05-07T10:40:00"
}
```

---

## Error Codes

| Code | Message | Meaning |
|------|---------|---------|
| 200 | OK | Success |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid input or missing required fields |
| 401 | Unauthorized | Missing or invalid token |
| 403 | Forbidden | Access denied |
| 404 | Not Found | Resource not found |
| 500 | Internal Server Error | Server error |
| 503 | Service Unavailable | Model not loaded |

---

## Example cURL Requests

### Register
```bash
curl -X POST http://localhost:5000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "SecurePass123!",
    "full_name": "John Doe"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "SecurePass123!"
  }'
```

### Make Prediction
```bash
curl -X POST http://localhost:5000/api/v1/predict \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@path/to/image.jpg"
```

### Get Analytics
```bash
curl -X GET http://localhost:5000/api/v1/analytics \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## Rate Limiting

API rate limit: **100 requests per hour** per user

Rate limit headers in response:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1715078400
```

---

## Pagination

Coming soon for list endpoints.

---

## API Versioning

Current version: **v1**

Future versions will be available at `/api/v2`, `/api/v3`, etc.

---

**Last Updated:** 2026-05-07