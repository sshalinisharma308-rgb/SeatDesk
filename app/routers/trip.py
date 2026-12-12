from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.connection import get_db
from app.models.trip import Trip
from app.models.route import Route
from app.models.booking import Booking
from datetime import datetime

router = APIRouter(prefix="/trips", tags=["Trips"])


@router.get("")
def get_trips(
    origin: str = None,
    destination: str = None,
    max_fare: int = None,
    db: Session = Depends(get_db)
):
    query = db.query(Trip, Route).join(
        Route, Trip.route_id == Route.id
    )
    query = query.filter(Trip.departure_at >= "2026-12-01 09:00:00")
    if origin:
        query = query.filter(Route.origin.ilike(f"%{origin}%"))

    if destination:
        query = query.filter(Route.destination.ilike(f"%{destination}%"))

    if max_fare is not None:
        query = query.filter(Trip.fare_inr <= max_fare)

    results = []

    for trip, route in query.all():
        booked_seats = db.query(
            func.coalesce(func.sum(Booking.seats), 0)
        ).filter(
            Booking.trip_id == trip.id,
            Booking.status.in_(["held", "confirmed"])
        ).scalar()

        results.append({
            "id": trip.id,
            "origin": route.origin,
            "destination": route.destination,
            "operator": trip.operator,
            "departure_at": trip.departure_at,
            "bus_type": trip.bus_type,
            "fare_inr": trip.fare_inr,
            "seats_left": trip.total_seats - booked_seats
        })

    return results