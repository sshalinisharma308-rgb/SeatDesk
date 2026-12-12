from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime

from app.database.connection import get_db
from app.models.booking import Booking
from app.models.trip import Trip
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingResponse
from app.core.security import get_current_user


router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


# Create a booking
@router.post(
    "/",
    response_model=BookingResponse,
    status_code=status.HTTP_201_CREATED
)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Only passengers can book
    if current_user.role != "passenger":
        raise HTTPException(
            status_code=403,
            detail="Only passengers can book trips"
        )

    # Find the trip
    trip = db.query(Trip).filter(
        Trip.id == booking.trip_id
    ).first()

    if trip is None:
        raise HTTPException(
            status_code=404,
            detail="Trip not found"
        )

    # Calculate already booked seats
    booked_seats = db.query(
        func.coalesce(func.sum(Booking.seats), 0)
    ).filter(
        Booking.trip_id == trip.id,
        Booking.status.in_(["held", "confirmed"])
    ).scalar()

    available_seats = trip.total_seats - booked_seats

    # Check seat availability
    if booking.seats > available_seats:
        raise HTTPException(
            status_code=400,
            detail="Not enough seats available"
        )

    # Calculate fare on the server
    new_booking = Booking(
        trip_id=trip.id,
        passenger_id=current_user.id,
        seats=booking.seats,
        amount_inr=trip.fare_inr * booking.seats,
        status="held",
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


# Get all bookings
@router.get("/", response_model=list[BookingResponse])
def get_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()


# Get one booking by ID
@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking