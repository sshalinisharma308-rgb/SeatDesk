import time
import logging
from fastapi import Request
from app.routers import route
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.connection import Base, engine
from app.models import User, Trip, Route, Booking, Ledger
from app.routers import booking, user,reports,trip,route,ai,advisory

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
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("seatdesk")


@app.middleware("http")
async def process_time_middleware(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    process_time = time.perf_counter() - start_time

    response.headers["X-Process-Time"] = str(process_time)

    logger.info(
        "%s %s completed in %.4f seconds",
        request.method,
        request.url.path,
        process_time
    )

    return response
#Register booking router
app.include_router(booking.router)
app.include_router(user.router)
app.include_router(reports.router)
app.include_router(trip.router)
app.include_router(route.router)
app.include_router(ai.router)
app.include_router(advisory.router)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def home():
    return {"message": "Welcome to SeatDesk!","status": "Application is running"}

