# FastAPI Backend (Dockerized)

This project contains a **FastAPI backend** with **2 APIs**, fully **Dockerized** for easy setup and deployment.  
The application includes **Swagger UI** for API testing and documentation.

---

## 🚀 Tech Stack

- FastAPI
- Python
- Docker
- Uvicorn
- Swagger UI

---

## ✨ Features

- Built REST APIs using FastAPI
- Dockerized backend for portability
- Auto-generated API documentation
- Easy to run on any system using Docker

---

## 🛠️ Prerequisites

- Docker
- Git

---

## 🐳 Run Using Docker

### 1. Clone the repository
```
git clone <repository-url>
cd <project-folder>
```
### 2. Build Docker image
```
docker build -t fastapi-backend
```

### 3. Run Docker container
```
docker run -d -p 8000:8000 fastapi-backend
```
### The server will start on:
```
http://localhost:8000
```



##  Swagger API Documentation

### You can check and test all APIs using Swagger UI:
```
http://localhost:8000/docs
```

### Alternative documentation:
```
http://localhost:8000/redoc
```

## Run Locally (Without Docker)
```
pip install -r requirements.txt
uvicorn main:app --reload
```
###Server URL:
```
http://127.0.0.1:8000
```

