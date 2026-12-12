from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.connection import Base, engine
from app.models import User, Trip, Route, Booking, Ledger
from app.routers import booking, user,reports,trip

#Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="SeatDesk",description="secured Intercity bus Seat Booking System",version="1..0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

#Register booking router
app.include_router(booking.router)
app.include_router(user.router)
app.include_router(reports.router)
app.include_router(trip.router)

@app.get("/")
def home():
    return {"message": "Welcome to SeatDesk!","status": "Application is running"}

