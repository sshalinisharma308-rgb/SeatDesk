SeatDesk – Bus Booking Management System

1. Run

Backend

Open the terminal in the main SeatDesk folder.

Activate the virtual environment:

.\venv\Scripts\Activate.ps1

Install dependencies if required:

pip install fastapi uvicorn sqlalchemy bcrypt

Start the backend:

python -m uvicorn main:app --reload

Backend URL: "http://127.0.0.1:8000"

Swagger documentation: "http://127.0.0.1:8000/docs"

Frontend

Open a second terminal:

cd web
python -m http.server 5500

Frontend URL: "http://localhost:5500"

2. Configuration

- Backend: FastAPI
- Database: SQLite
- ORM: SQLAlchemy
- Authentication: JWT Bearer token
- Frontend: HTML, CSS and JavaScript
- CORS: Allows frontend origin "http://localhost:5500"
- Seed data: "seed_data.py"
- Database initialization: "load_seed.py"

Demo login:

- Email: "diya@mail.com"
- Password: "SeatDesk@2026"

3. API Endpoint Table

Method| Endpoint| Purpose
GET| "/users/"| Get users
GET| "/users/{user_id}"| Get user by ID
POST| "/users/"| Create user
POST| "/users/login"| User login
GET| "/trips"| Search available trips
POST| "/bookings/"| Create a booking
GET| "/reports/1"| Report 1
GET| "/reports/2"| Report 2
GET| "/reports/3"| Report 3
GET| "/reports/4"| Report 4
GET| "/reports/5"| Report 5

4. Algorithms

- Trip search uses origin, destination and maximum-fare filters.
- Fare validation checks for a positive whole number.
- Available seats are calculated by subtracting held and confirmed booking seats from total seats.
- Booking creation stores passenger, trip, seat count, amount and booking status.
- Passwords are hashed using bcrypt.

5. Verification Log

Frontend verification: F1–F10

Test| Verification| Result
F1| Initial trip loading| Tested
F2| Pune to Goa search| Passed
F3| Invalid maximum fare| Passed
F4| Maximum fare filtering| Passed
F5| No trips found| Tested
F6| Booking without login| Passed
F7| Login validation| Passed
F8| Access token in Local Storage| Passed
F9| Booking creation| Passed
F10| Available seat count| Passed

Booking verification

- Booking ID: 111
- Route: Pune to Goa
- Amount: INR 620
- Status: Held
- Available seats after booking: 40

Seed data verification

Database successfully initialized:

- Users: 20
- Routes: 10
- Trips: 50
- Bookings: 110
- Ledger entries: 102

Additional verification

Backend and frontend were started successfully. Login returned HTTP 200, and the access token was stored in browser Local Storage.