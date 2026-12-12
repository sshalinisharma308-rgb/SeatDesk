from fastapi import APIRouter,Depends ,HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.booking import Booking
from app.schemas.booking import BookingCreate, BookingResponse
from datetime import datetime

router = APIRouter(
    prefix="/bookings",
    tags=["Bookings"]
)


@router.post("/", response_model=BookingResponse)
def create_booking(
    booking: BookingCreate,
    db: Session = Depends(get_db)
):
    new_booking = Booking(
    trip_id=booking.trip_id,
    passenger_id=booking.passenger_id,
    seats=booking.booking_seats,
    amount_inr=booking.total_amount,
    status=booking.status,
    created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
)

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return new_booking


@router.get("/", response_model=list[BookingResponse])
def get_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()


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