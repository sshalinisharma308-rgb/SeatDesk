# SeatDesk – Bus Booking Management System

## 1. Project Overview

SeatDesk is a bus booking management system developed using FastAPI, Python, SQLAlchemy, SQLite, HTML, CSS and JavaScript.

The application supports user authentication, trip searching, seat booking, booking management, reports and AI-assisted trip search.

## 2. Project Structure

```text
SeatDesk/
├── app/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── routers/
│   └── schemas/
├── sql/
├── web/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   ├── api.js
│   │   └── app.js
│   └── index.html
├── .env.example
├── .gitignore
├── main.py
├── seed_data.py
├── load_seed.py
├── llm_client.py
├── mock_llm.py
├── advisories.py
├── requirements.txt
└── README.md
```

## 3. Requirements

- Python 3.10 or later
- pip
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Modern web browser

## 4. Installation and Run Instructions

Run all backend commands from the main SeatDesk folder.

### Step 1: Create a virtual environment

```powershell
python -m venv venv
```

### Step 2: Activate the virtual environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Copy `.env.example` to `.env` and configure the required values.

### Step 5: Initialize the database and seed data

```powershell
python load_seed.py
```

### Step 6: Start the backend

```powershell
python -m uvicorn main:app --reload
```

Backend URL:

http://127.0.0.1:8000

Swagger API documentation:

http://127.0.0.1:8000/docs

### Step 7: Start the frontend

Open a second terminal:

```powershell
cd web
python -m http.server 5500
```

Frontend URL:

http://localhost:5500

## 5. Configuration

Environment variables are configured using `.env`.

| Variable | Purpose |
|---|---|
| DATABASE_URL | Database connection URL |
| JWT_SECRET | Secret used for JWT authentication |
| JWT_EXPIRE_MINUTES | JWT token expiry time |
| LLM_MODE | LLM configuration mode |
| GEMINI_API_KEY | Optional Gemini API key |

Default database: SQLite.

Default LLM mode: mock.

Never commit the private `.env` file or expose JWT secrets.

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| SQLAlchemy | ORM and database operations |
| SQLite | Database |
| JWT | Authentication |
| bcrypt | Password hashing |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interaction |
| Swagger UI | API testing |

## 7. API Endpoints

### Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /auth/register | Register a user |
| POST | /auth/login | User login |
| GET | /auth/me | Current authenticated user |

### Trips

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /trips | Search and filter trips |

### Bookings

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /bookings/ | Create a booking |
| GET | /bookings/ | Get bookings |
| GET | /bookings/{booking_id} | Get booking by ID |

### Routes

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /routes/{route_id}/timetable | Get route timetable |

### Reports

The application provides five report endpoints.

Refer to the registered routes in `app/routers/reports.py` for their exact paths.

### AI Search

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /ai/search | AI-assisted trip search |

### Advisories

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /advisories/search | Search travel advisories |

## 8. Main Features

- User registration and login.
- JWT Bearer authentication.
- Password hashing using bcrypt.
- Trip searching by origin and destination.
- Maximum-fare filtering.
- Available-seat calculation.
- Passenger booking creation.
- Server-side booking fare calculation.
- Booking status management.
- Route timetable.
- SQL reports.
- AI-assisted trip search.
- Advisory search.
- Responsive trip-card frontend.

## 9. Algorithms and Complexity

| Algorithm | Purpose | Complexity |
|---|---|---|
| Merge sorted lists | Combine two sorted operator trip lists | O(n + m) |
| Second highest fare | Find second highest fare | O(n log n) |
| Duplicate bookings | Identify duplicate booking pairs | Depends on implementation |
| Nested budget pairs | Find pairs within a budget | O(n²) |
| Hashed budget pairs | Find pairs using a hash-based approach | O(n) expected, excluding output |

## 10. Seed Data Verification

The seed data checkpoint contains:

| Record type | Count |
|---|---:|
| Users | 20 |
| Routes | 10 |
| Trips | 50 |
| Bookings | 110 |
| Ledger entries | 102 |

These are the expected seed checkpoint counts.

## 11. Verification Log

### Frontend checks

| Test | Description | Recorded result |
|---|---|---|
| F1 | Initial trip loading | Tested |
| F2 | Pune to Goa search | Passed |
| F3 | Invalid maximum fare | Passed |
| F4 | Maximum-fare filtering | Passed |
| F5 | No trips found | Tested |
| F6 | Booking without login | Passed |
| F7 | Login validation | Passed |
| F8 | Access token storage | Passed |
| F9 | Booking creation | Previously tested; final retest pending |
| F10 | Available-seat count | Previously tested; final retest pending |

### Backend and algorithm checks

- C1: Algorithm checkpoint checks completed.
- C2: Route timetable main check completed.
- C3: AI trip search main check completed.
- C4: Advisory search main check completed.

### Database checks

- Seed data loaded.
- Expected record counts checked.
- SQL reports R1–R5 require final output verification.

### Final verification

- FastAPI application startup: successful.
- Swagger documentation: accessible.
- Frontend files: reviewed.
- JWT booking authorization: final verification pending.

## 12. Demo Login

Passenger demo account:

- Email: `diya@mail.test`
- Password: `SeatDesk@2026`

Use this account only in the local development environment.

## 13. Security

- Passwords are hashed using bcrypt.
- JWT tokens are used for authentication.
- Protected booking operations require Bearer authentication.
- The private `.env` file must not be committed to GitHub.
- `.env.example` is provided as a configuration template.
- Database files and virtual environments should be excluded from Git.

## 14. CORS

The frontend development origin is:

```text
http://localhost:5500
```

The backend is configured to allow this frontend origin.

## 15. Project Status

SeatDesk backend, algorithm, AI, advisory and frontend components have been implemented.

Final verification, documentation review and GitHub submission checks remain before assignment submission.