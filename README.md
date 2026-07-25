# 📊 Python Executive Sales Dashboard (Dockerized)

A modern, interactive analytics and sales dashboard built in Python using **Streamlit**, **Plotly**, and **Pandas**, containerized with **Docker** & **Docker Compose**.

---

## 🐳 Running with Docker (Recommended)

### Method 1: Using standard Docker CLI

#### 1. Build the Docker Image
```powershell
docker build -t python-dashboard .
```

#### 2. Run the Container
```powershell
docker run -d -p 8501:8501 --name python_dashboard_app python-dashboard
```

#### 3. Access the Dashboard
Open your browser and navigate to:
- **`http://localhost:8501`**

#### 4. Stop the Container when done
```powershell
docker stop python_dashboard_app
docker rm python_dashboard_app
```

---

### Method 2: Using Docker Compose (Easiest)

#### 1. Start the Container
```powershell
docker compose up -d --build
```

#### 2. Stop the Container
```powershell
docker compose down
```

---

## 🐍 Running Locally (Without Docker)

If you prefer to run locally using Python:

```powershell
cd c:\Users\Dell\OneDrive\Desktop\py
pip install -r requirements.txt
streamlit run app.py
```

---

## ⚙️ Changes Made for Docker Support

1. **`Dockerfile`**:
   - Uses lightweight `python:3.10-slim` base image.
   - Sets up work directory `/app`.
   - Installs system dependencies (`curl`, `build-essential`).
   - Installs Python requirements with caching layer optimization.
   - Binds Streamlit server to `0.0.0.0:8501` for external container access.
   - Configures health checks.
2. **`.dockerignore`**: Excludes virtual environments, cache files, and unnecessary repository metadata.
3. **`docker-compose.yml`**: Simplifies 1-command startup (`docker compose up`).
