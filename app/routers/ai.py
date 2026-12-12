from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.trip import Trip
from app.models.route import Route
from app.models.booking import Booking
from llm_client import extract_trip_query
from seed_data import DESK_NOW

router = APIRouter(tags=["AI Search"])


class AISearchRequest(BaseModel):
    query: str


@router.post("/ai/search")
def ai_search(body: AISearchRequest, db: Session = Depends(get_db)):
    try:
        parsed = extract_trip_query(body.query)
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to parse trip request"
        )

    query = (
        db.query(Trip)
        .join(Route, Trip.route_id == Route.id)
        .filter(Trip.departure_at >= DESK_NOW)
    )

    if parsed.origin:
        query = query.filter(Route.origin.ilike(parsed.origin))

    if parsed.destination:
        query = query.filter(Route.destination.ilike(parsed.destination))

    if parsed.bus_type:
        query = query.filter(Trip.bus_type.ilike(parsed.bus_type))

    if parsed.max_fare_inr is not None:
        query = query.filter(Trip.fare_inr <= parsed.max_fare_inr)

    trips = query.order_by(Trip.id.asc()).all()

    results = []

    for trip in trips:
        bookings = db.query(Booking).filter(
            Booking.trip_id == trip.id,
            Booking.status.in_(["held", "confirmed"])
        ).all()

        booked_seats = sum(b.seats for b in bookings)

        route_obj = db.query(Route).filter(Route.id == trip.route_id).first()

        results.append({
              "id": trip.id,
            "origin": route_obj.origin,
            "destination": route_obj.destination,
            "operator": trip.operator,
            "departure_at": trip.departure_at,
            "bus_type": trip.bus_type,
            "fare_inr": trip.fare_inr,
            "seats_left": max(0, trip.total_seats - booked_seats)
        })

    return {
        "parsed": parsed.model_dump(),
        "total": len(results),
        "trips": results[:5]
    }