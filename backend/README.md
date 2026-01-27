# 🔧 Backend - FastAPI Application

## 📋 Overview

This is the backend server for the Patient Management System, built with **FastAPI** - a modern, fast (high-performance) web framework for building APIs with Python 3.8+.

---

## 📁 Structure

```
backend/
├── main.py                    ← Main FastAPI application
├── requirements.txt           ← Python dependencies
├── README.md                  ← This file
│
├── routers/                   ← Modular API routes
│   ├── __init__.py
│   ├── users.py               ← User management endpoints
│   └── forecast.py            ← Forecasting endpoints
│
├── pydantic/                  ← Pydantic learning examples
│   ├── 1_pydantic_why.py      ← Introduction to Pydantic
│   ├── 2_field_validator.py   ← Field validation
│   ├── 3_model_validator.py   ← Model validation
│   ├── 4_computed_fields.py   ← Computed properties
│   ├── 5_nested_models.py     ← Nested data models
│   └── 6_serialization.py     ← Data serialization
│
└── data/                      ← Data storage
    └── patients.json          ← Patient database (JSON)
```

---

## 🚀 Getting Started

### Install Dependencies

```powershell
# From project root
pip install -r backend/requirements.txt
```

### Run the Server

```powershell
# Development mode with auto-reload
uvicorn backend.main:app --reload

# Production mode
uvicorn backend.main:app --host 0.0.0.0 --port 8000

# Custom port
uvicorn backend.main:app --reload --port 8001
```

### Access API Documentation

Once running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

---

## 📚 Key Components

### 1. Main Application (`main.py`)

**Core Features:**
- FastAPI app instance
- CORS middleware for frontend communication
- Patient CRUD operations
- Router integration
- Pydantic models with validation

**Pydantic Models:**
- `Patient` - Full patient data with validation
- `PatientUpdate` - Partial update model (optional fields)

**Computed Fields:**
- BMI calculation
- Health verdict (Underweight, Normal, Obese)

### 2. Routers

**Purpose:** Modular organization of endpoints

**`routers/users.py`:**
- User management endpoints
- Demonstrates router structure

**`routers/forecast.py`:**
- Forecasting functionality
- Example of specialized routes

### 3. Data Storage (`data/patients.json`)

Simple JSON file-based storage for development.

**Structure:**
```json
{
  "P001": {
    "name": "John Doe",
    "city": "Mumbai",
    "age": 30,
    "gender": "male",
    "height": 1.75,
    "weight": 70,
    "bmi": 22.86,
    "verdict": "Normal"
  }
}
```

---

## 🔌 API Endpoints

### Patient Management

```
GET     /                       - Welcome message
GET     /about                  - About information
GET     /view                   - List all patients
GET     /patient/{patient_id}   - Get specific patient
GET     /sort                   - Sort patients (query params: sort_by, order)
POST    /create                 - Create new patient
PUT     /edit/{patient_id}      - Update patient
DELETE  /delete/{patient_id}    - Delete patient
```

### Users Router

```
GET     /users/                 - List users
GET     /users/{user_id}        - Get user by ID
POST    /users/create           - Create user
```

### Forecasting Router

```
GET     /forecasting/           - Get forecast data
POST    /forecasting/train      - Train forecast model
```

---

## 🔍 Code Examples

### Creating a New Endpoint

```python
@app.get("/my-endpoint")
def my_function():
    return {"message": "Hello World"}
```

### With Path Parameter

```python
@app.get("/item/{item_id}")
def get_item(item_id: str):
    return {"item_id": item_id}
```

### With Query Parameters

```python
@app.get("/search")
def search(q: str, limit: int = 10):
    return {"query": q, "limit": limit}
```

### With Request Body (Pydantic Model)

```python
class Item(BaseModel):
    name: str
    price: float

@app.post("/items")
def create_item(item: Item):
    return {"name": item.name, "price": item.price}
```

---

## 🛡️ Data Validation

### Pydantic Models

```python
class Patient(BaseModel):
    id: Annotated[str, Field(..., description='Patient ID')]
    age: Annotated[int, Field(..., gt=0, lt=120)]  # Age between 0-120
    height: Annotated[float, Field(..., gt=0)]     # Height > 0
```

**Validation Rules:**
- Type checking (str, int, float, etc.)
- Range validation (gt, lt, ge, le)
- Pattern matching (regex)
- Custom validators

---

## 🔧 Configuration

### CORS Settings

Edit `main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Production Settings:

```python
allow_origins=[
    "https://yourdomain.com",
    "https://www.yourdomain.com"
]
```

### Data File Location

```python
# In load_data() and save_data()
DATA_FILE = 'data/patients.json'
```

---

## 🧪 Testing

### Using Swagger UI

1. Go to http://localhost:8000/docs
2. Click on an endpoint
3. Click "Try it out"
4. Fill in parameters
5. Click "Execute"

### Using curl

```powershell
# GET request
curl http://localhost:8000/view

# POST request
curl -X POST http://localhost:8000/create `
  -H "Content-Type: application/json" `
  -d '{
    "id": "P999",
    "name": "Test Patient",
    "city": "Delhi",
    "age": 30,
    "gender": "male",
    "height": 1.75,
    "weight": 70
  }'

# PUT request
curl -X PUT http://localhost:8000/edit/P999 `
  -H "Content-Type: application/json" `
  -d '{"age": 31}'

# DELETE request
curl -X DELETE http://localhost:8000/delete/P999
```

### Using Python requests

```python
import requests

# GET
response = requests.get('http://localhost:8000/view')
print(response.json())

# POST
data = {
    "id": "P999",
    "name": "Test",
    "city": "Mumbai",
    "age": 30,
    "gender": "male",
    "height": 1.75,
    "weight": 70
}
response = requests.post('http://localhost:8000/create', json=data)
print(response.json())
```

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `fastapi` | 0.115.5 | Web framework |
| `uvicorn` | 0.32.1 | ASGI server |
| `pydantic` | 2.10.2 | Data validation |
| `python-multipart` | 0.0.17 | Form data parsing |

---

## 🔐 Security Considerations

### For Production:

1. **CORS**: Restrict to specific origins
2. **Authentication**: Add JWT or OAuth2
3. **HTTPS**: Use SSL/TLS certificates
4. **Rate Limiting**: Prevent abuse
5. **Input Validation**: Already handled by Pydantic
6. **Environment Variables**: Use for sensitive data

---

## 🚀 Deployment

### Using Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Using Heroku

```powershell
# Procfile
web: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

### Using Railway/Render

Simply connect your Git repository and set:
- **Build Command**: `pip install -r backend/requirements.txt`
- **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

---

## 🐛 Common Issues

### Port Already in Use

```powershell
# Solution: Use different port
uvicorn backend.main:app --reload --port 8001
```

### Module Not Found

```powershell
# Solution: Install dependencies
pip install -r backend/requirements.txt
```

### CORS Error

```python
# Solution: Check CORS middleware in main.py
# Make sure allow_origins includes your frontend URL
```

---

## 📚 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

---

## 🎯 Next Steps

### Improvements:

1. **Database Integration**
   - Replace JSON with PostgreSQL/MongoDB
   - Add SQLAlchemy or Tortoise ORM

2. **Authentication**
   - JWT tokens
   - OAuth2 with Password flow
   - User roles and permissions

3. **Testing**
   - Unit tests with pytest
   - Integration tests
   - Test coverage

4. **Advanced Features**
   - Caching (Redis)
   - Background tasks (Celery)
   - WebSockets for real-time updates
   - File uploads

5. **Documentation**
   - API versioning
   - Extended OpenAPI schemas
   - Custom response models

---

**Happy Coding! 🚀**
