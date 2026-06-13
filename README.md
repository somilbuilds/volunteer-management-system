```
██╗   ██╗███╗   ███╗███████╗
██║   ██║████╗ ████║██╔════╝
██║   ██║██╔████╔██║███████╗
╚██╗ ██╔╝██║╚██╔╝██║╚════██║
 ╚████╔╝ ██║ ╚═╝ ██║███████║
  ╚═══╝  ╚═╝     ╚═╝╚══════╝
  Volunteer Management System
```

> A production-ready backend system for managing volunteers in mission-driven organizations.

![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-green?style=flat-square&logo=fastapi)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-blue?style=flat-square&logo=postgresql)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## Overview

A full-stack volunteer management system built with FastAPI and PostgreSQL. Designed for organizations that need a reliable backend to register, track, and manage volunteers across cities and skill sets. Ships with a clean React UI, JWT-based admin authentication, RESTful API with auto-generated Swagger docs, and CSV export.

---

## Features

- 🔐 Admin registration and JWT login (bcrypt password hashing)
- 👤 Full volunteer CRUD — create, read, update, delete
- 🔍 Filter volunteers by city, skill, or active status
- 📥 One-click CSV export of all volunteer records
- 🖥️ React frontend — no build tools, works out of the box
- 📄 Auto-generated Swagger docs at `/docs`
- 🗄️ SQLAlchemy ORM + Alembic migrations
- ⚙️ Environment-based configuration via `.env`

---

## Tech Stack

| Layer      | Technology                                  |
|------------|---------------------------------------------|
| Backend    | FastAPI, Python 3.13                        |
| Database   | PostgreSQL 18, SQLAlchemy ORM, Alembic      |
| Auth       | JWT (python-jose), bcrypt (passlib)         |
| Frontend   | React via CDN, Tailwind CSS via CDN         |

---

## Project Structure

```
├── app/
│   ├── main.py            # FastAPI app entry point
│   ├── models.py          # SQLAlchemy database models
│   ├── schemas.py         # Pydantic request/response schemas
│   ├── database.py        # Database connection setup
│   ├── auth.py            # JWT authentication logic
│   └── routers/
│       ├── auth.py        # Auth endpoints
│       └── volunteers.py  # Volunteer CRUD endpoints
├── alembic/               # Database migrations
│   └── versions/
├── static/
│   └── index.html         # React frontend (single file)
├── .env.example
├── requirements.txt
└── README.md
```

---

## Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/yourusername/volunteer-management-system.git
cd volunteer-management-system
```

**2. Create and activate virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**
```bash
# Windows
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

Edit `.env`:
```
DATABASE_URL=postgresql://postgres:yourpassword@localhost/volunteer_db
SECRET_KEY=anyrandomstring123
ALGORITHM=HS256
```

**5. Create the database**

Open pgAdmin or psql and create a database named `volunteer_db`.

**6. Run migrations**
```bash
alembic upgrade head
```

**7. Start the server**
```bash
uvicorn app.main:app --reload
```

---

## Access

| What | URL |
|------|-----|
| UI Dashboard | http://127.0.0.1:8000/static/index.html |
| Swagger API Docs | http://127.0.0.1:8000/docs |

---

## Demo Credentials

> First create the admin by hitting `POST /auth/register`, then login with these.

```
Username : admin
Password : admin123
```

Or via curl:
```bash
curl -X POST http://127.0.0.1:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin123"}'
```

---

## Authentication

Login and get your token:
```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

Use the token on all protected routes:
```bash
curl http://127.0.0.1:8000/volunteers \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

JWT tokens expire after 60 minutes.

---

## API Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/register` | No | Register a new admin |
| POST | `/auth/login` | No | Login and receive JWT token |
| POST | `/volunteers` | Yes | Add a new volunteer |
| GET | `/volunteers` | Yes | List all volunteers |
| GET | `/volunteers/{id}` | Yes | Get a single volunteer |
| PUT | `/volunteers/{id}` | Yes | Update volunteer details |
| DELETE | `/volunteers/{id}` | Yes | Delete a volunteer |
| GET | `/volunteers/export/csv` | Yes | Download all volunteers as CSV |

### Volunteer Filters

`GET /volunteers` supports optional query params:

- `city` — partial, case-insensitive match
- `skill` — partial, case-insensitive match  
- `is_active` — `true` or `false`

```bash
curl "http://127.0.0.1:8000/volunteers?city=Delhi&skill=teaching&is_active=true" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## License

MIT — free to use, modify, and distribute.