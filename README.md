# FastAPI File Upload Service

## 📌 Task Description
Build a simple **FastAPI application** that supports:

1. **File Upload Router**  
   - Accept a file upload request.  
   - Store the file.  
   - Return a URL to access the uploaded file.  

2. **File Serving Router**  
   - Serve files via their generated URLs.  
   - Uploaded files should be accessible through these URLs.  

The app should run inside **Docker** using `docker-compose`.

---

## 🚀 Requirements
- Python 3.10+
- FastAPI
- Docker & Docker Compose

---

## 🛠️ Development Notes
- Use **clean code style** (PEP8).  
- Follow **modular design patterns** (services, routers, utils, etc.).  
- Ensure **readability, scalability, and maintainability**.  
- Optimize code where possible without over-engineering.  

---

## ✅ Acceptance Criteria
1. The application runs with `docker-compose up`.  
2. File upload API works and returns a valid URL.  
3. Uploaded files are accessible via the generated URL.  
4. Code is:
   - Well-structured & modular.  
   - Beautifully written & consistent with good practices.  
   - Easy to read and maintain.  
   - Efficient and optimized for basic usage.  

---

## ▶️ Getting Started

### 1. Clone the Repository
```bash
git clone <repo-url>
cd <repo>



## my readme
This project is a simple FastAPI service with the following features:

- File Upload: Receives files, stores them, and returns a URL to access the uploaded file.  
- File Download: Allows downloading the uploaded files via their URL.  
- Error Handling: Specific errors (404 and 500) are handled globally with JSON responses.  
- Clean & Modular Structure: Includes services, models, routers, and a global exception handler.  
- Response Management: Uses Pydantic model for upload responses and FileResponse for file downloads.

App structure
   app/
   ├── core/
   │   ├── config.py
   │   └── exception_handler.py
   ├── exceptions.py
   ├── models/
   │   └── file_model.py
   ├── routers/
   │   ├── upload.py
   │   └── files.py
   ├── services/
   │   └── file_service.py
   └── main.py
   
   core/ → تنظیمات و هندلر سراسری خطا
