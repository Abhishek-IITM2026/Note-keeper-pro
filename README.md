
# Notes Keeper Pro

## Overview
A full-stack Notes Keeper application built with Flask, SQLAlchemy, Flask-Security-Too, Vue 3, Vite, and Axios.

## Features
- User registration and login
- Token Authentication
- Create, read, update, and delete notes
- Search notes
- Protected APIs
- Responsive UI
- REST API Architecture

## Tech Stack
- Flask
- SQLAlchemy
- Flask-Security-Too
- Vue 3
- Vite
- Axios
- SQLite

## Run The Project

Open two terminal windows: one for the backend and one for the frontend.

### 1. Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

The backend runs at:

```text
http://127.0.0.1:5000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at:

```text
http://127.0.0.1:5173
```

Open this URL in your browser:

```text
http://127.0.0.1:5173/
```

Do not open `frontend/index.html` directly with a `file://` URL. The Vue app must run through Vite using `npm run dev`.

## API Routes

### Authentication

```text
POST /register
POST /login
```

### Notes

```text
GET /api/notes
POST /api/notes
PUT /api/notes/<id>
DELETE /api/notes/<id>
```

## Notes

- The SQLite database is created automatically inside `backend/instance/notes.db`.
- If you delete `backend/venv` or `frontend/node_modules`, rerun the setup commands above.
- Keep the backend running while using the frontend, because the Vue app calls the Flask API.
