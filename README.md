# 🏥 Patient Management System - Full Stack Application

A complete **FastAPI + Vanilla JavaScript** application demonstrating REST API design, CRUD operations, and frontend-backend integration.

---

## 🎯 Project Overview

This project is a **Patient Management System** that showcases:
- ✅ FastAPI backend with full CRUD operations
- ✅ Pydantic models with validation and computed fields
- ✅ Modular router architecture
- ✅ Vanilla JavaScript frontend (no frameworks needed!)
- ✅ Clean separation of HTML, CSS, and JavaScript
- ✅ Professional project structure

---

## 📁 Project Structure

```
FastAPI_code/
│
├── 📄 README.md                  ← You are here
├── 📄 QUICK_START.md             ← Quick start guide
├── 📄 API_USAGE_GUIDE.md         ← API documentation
├── 📄 .gitignore                 ← Git ignore file
│
├── 📁 backend/                   ← Backend (FastAPI)
│   ├── main.py                   ← Main FastAPI application
│   ├── requirements.txt          ← Python dependencies
│   ├── README.md                 ← Backend documentation
│   │
│   ├── routers/                  ← Modular API routes
│   │   ├── users.py              ← User endpoints
│   │   └── forecast.py           ← Forecasting endpoints
│   │
│   ├── pydantic/                 ← Pydantic learning examples
│   │   ├── 1_pydantic_why.py
│   │   ├── 2_field_validator.py
│   │   ├── 3_model_validator.py
│   │   ├── 4_computed_fields.py
│   │   ├── 5_nested_models.py
│   │   └── 6_serialization.py
│   │
│   └── data/                     ← Data storage
│       └── patients.json         ← Patient database
│
└── 📁 frontend/                  ← Frontend (HTML/CSS/JS)
    ├── index.html                ← Main HTML structure
    ├── README.md                 ← Frontend documentation
    ├── CONNECTION_GUIDE.md       ← Connection guide
    │
    ├── css/                      ← Stylesheets
    │   └── styles.css
    │
    └── js/                       ← JavaScript files
        └── api.js                ← API integration logic
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- A modern web browser
- Basic understanding of REST APIs

### 1️⃣ Install Dependencies

```powershell
# Navigate to project root
cd "path\to\FastAPI_code"

# Install Python dependencies
pip install -r backend/requirements.txt
```

### 2️⃣ Start Backend Server

```powershell
# Start FastAPI server
uvicorn backend.main:app --reload
```

Backend runs at: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

### 3️⃣ Open Frontend

Simply **double-click** `frontend/index.html` or open it in your browser.

That's it! No build process needed! 🎉

---

## 📚 Features

### Backend Features:

- ✅ **RESTful API Design** - GET, POST, PUT, DELETE operations
- ✅ **Pydantic Models** - Data validation with type hints
- ✅ **Computed Fields** - Auto-calculate BMI and health verdict
- ✅ **Router Architecture** - Modular, scalable code organization
- ✅ **CORS Enabled** - Frontend-backend communication
- ✅ **Error Handling** - Proper HTTP status codes and messages
- ✅ **Auto Documentation** - Swagger UI and ReDoc
- ✅ **JSON Storage** - Simple file-based database

### Frontend Features:

- ✅ **Vanilla JavaScript** - No frameworks, pure JS
- ✅ **Separated Files** - HTML, CSS, JS in separate files
- ✅ **Fetch API** - Modern HTTP requests with async/await
- ✅ **Responsive Design** - Mobile-friendly interface
- ✅ **Error Handling** - User-friendly error messages
- ✅ **Loading States** - Visual feedback during API calls
- ✅ **Form Validation** - Client-side input validation
- ✅ **Clean UI** - Professional gradient design

---

## 🎓 What You'll Learn

### Full Stack Concepts:
- 📖 REST API design and implementation
- 📖 HTTP methods (GET, POST, PUT, DELETE)
- 📖 Request/Response cycle
- 📖 JSON data exchange
- 📖 CORS and security
- 📖 Frontend-backend integration

### Backend (Python/FastAPI):
- 📖 FastAPI framework basics
- 📖 Pydantic for data validation
- 📖 Path and Query parameters
- 📖 Request body handling
- 📖 Router modules
- 📖 Middleware (CORS)
- 📖 Exception handling

### Frontend (HTML/CSS/JavaScript):
- 📖 HTML5 semantic elements
- 📖 CSS3 styling and animations
- 📖 JavaScript ES6+ features
- 📖 Fetch API for HTTP requests
- 📖 Async/await patterns
- 📖 DOM manipulation
- 📖 Event handling

---

## 📖 API Endpoints

### Patient Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/about` | About information |
| GET | `/view` | List all patients |
| GET | `/patient/{id}` | Get specific patient |
| GET | `/sort?sort_by=field&order=asc` | Sort patients |
| POST | `/create` | Create new patient |
| PUT | `/edit/{id}` | Update patient |
| DELETE | `/delete/{id}` | Delete patient |

### Routers

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users/` | List users |
| GET | `/users/{id}` | Get user by ID |
| POST | `/users/create` | Create user |
| GET | `/forecasting/` | Get forecast |
| POST | `/forecasting/train` | Train model |

---

## 🔧 Configuration

### Backend Configuration

Edit `backend/main.py`:

```python
# Change data file location
DATA_FILE = 'data/patients.json'

# Change CORS settings
allow_origins=["http://localhost:3000"]  # Specific origin
```

### Frontend Configuration

Edit `frontend/js/api.js`:

```javascript
// Change API URL
const API_BASE_URL = 'http://localhost:8000';  // Your backend URL
```

---

## 📱 Screenshots & Usage

### Main Interface
- 7 sections demonstrating different API operations
- Color-coded buttons (Green=GET, Blue=POST, Orange=PUT, Red=DELETE)
- Real-time response display

### Interactive Features
1. **View Patients** - See all patient records
2. **Get by ID** - Fetch specific patient details
3. **Sort Data** - Sort by height, weight, or BMI
4. **Create Patient** - Add new patient records
5. **Update Patient** - Modify existing data
6. **Delete Patient** - Remove records
7. **Router Examples** - Test modular endpoints

---

## 🧪 Testing

### Test Backend (via Swagger UI)

1. Go to: http://localhost:8000/docs
2. Try the interactive API documentation
3. Test each endpoint directly

### Test Frontend

1. Open `frontend/index.html`
2. Open browser console (F12)
3. Click buttons and watch the network requests
4. See responses in real-time

### Manual Testing

```powershell
# Test with curl
curl http://localhost:8000/view

# Test specific patient
curl http://localhost:8000/patient/P001

# Test POST
curl -X POST http://localhost:8000/create `
  -H "Content-Type: application/json" `
  -d '{"id":"P999","name":"Test","city":"Mumbai","age":30,"gender":"male","height":1.75,"weight":70}'
```

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** ModuleNotFoundError
```powershell
# Solution: Install dependencies
pip install -r backend/requirements.txt
```

**Problem:** Address already in use
```powershell
# Solution: Change port
uvicorn backend.main:app --reload --port 8001
```

### Frontend Issues

**Problem:** CORS Error
```
# Solution: Make sure CORS middleware is enabled in backend/main.py
```

**Problem:** Failed to fetch
```
# Solution: 
1. Check if backend is running
2. Verify API_BASE_URL in frontend/js/api.js
3. Check browser console for errors
```

---

## 📚 Documentation Files

- **QUICK_START.md** - Get started in 3 steps
- **API_USAGE_GUIDE.md** - Complete API reference with examples
- **backend/README.md** - Backend architecture details
- **frontend/README.md** - Frontend structure guide
- **frontend/CONNECTION_GUIDE.md** - How frontend connects to backend

---

## 🤝 Contributing

This is a learning project! Feel free to:
- Add new features
- Improve the UI/UX
- Add more API endpoints
- Implement authentication
- Add database integration
- Create tests

---

## 📝 License

This project is for educational purposes. Feel free to use, modify, and learn from it!

---

## 🎯 Next Steps

### Enhance Your Skills:

1. **Add Features**
   - Search functionality
   - Pagination
   - Filters and sorting
   - Export to CSV

2. **Improve Backend**
   - Add authentication (JWT)
   - Use real database (PostgreSQL, MongoDB)
   - Add validation middleware
   - Implement logging

3. **Improve Frontend**
   - Add a framework (React, Vue)
   - Add state management
   - Implement charts (Chart.js)
   - Add animations

4. **Deploy**
   - Backend: Heroku, Railway, AWS
   - Frontend: Netlify, Vercel, GitHub Pages
   - Full Stack: Docker containers

---

## 🙏 Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [Pydantic](https://pydantic-docs.helpmanual.io/) - Data validation
- [Uvicorn](https://www.uvicorn.org/) - ASGI server
- Vanilla JavaScript - No frameworks needed!

---

## 📧 Support

For questions or issues:
1. Check the documentation files
2. Review the code comments
3. Open browser console (F12) for debugging
4. Check FastAPI logs in terminal

---

**Happy Learning! 🚀**

Built with ❤️ for learning Full Stack Development
