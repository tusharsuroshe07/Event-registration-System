# Event Registration System

## Description
This is a full-stack Event Registration System that allows users to view, search, and register for various events, as well as an API that can be used to create events. The application is built with a modern technology stack, featuring a reactive frontend and a robust, high-performance backend.

### Tech Stack
- **Frontend**: Vue.js 3, Vite, Axios, Vue Router
- **Backend**: Python, FastAPI, SQLAlchemy
- **Database**: MySQL

## Prerequisites
Before running the application, make sure you have the following installed on your system:
- Python 3.x
- Node.js & npm
- MySQL Server

## Database Setup
1. Start your MySQL Server.
2. Create a database named `event_registration`.
3. The backend connects to the database using the following credentials by default (which can be updated in `backend/database.py`):
   - **User**: `root`
   - **Password**: `i3f7ceze`
   - **Host**: `localhost`
   - **Database Name**: `event_registration`

The necessary tables will be automatically created by SQLAlchemy when the backend server starts.

## How to Run

### 1. Backend Setup
Open a terminal and navigate to the `backend` directory:
```bash
cd backend
```

Activate the virtual environment:
- **Windows**:
  ```bash
  venv\Scripts\activate
  ```
- **Linux/Mac**:
  ```bash
  source venv/bin/activate
  ```

*(Optional)* If you need to install the dependencies:
```bash
pip install fastapi uvicorn sqlalchemy pymysql
```

Run the FastAPI development server:
```bash
uvicorn main:app --reload
```
- The backend API will be running at `http://127.0.0.1:8000`.
- You can access the interactive API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

### 2. Frontend Setup
Open a **new** terminal and navigate to the `frontend` directory:
```bash
cd frontend
```

Install the required npm packages:
```bash
npm install
```

Start the Vite development server:
```bash
npm run dev
```
- The frontend application will be available at the URL provided in your terminal (typically `http://localhost:5173` or `http://127.0.0.1:5173`).
