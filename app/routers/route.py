from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.route import Route
from app.models.trip import Trip
from app.routers.algo import merge_sorted
from datetime import datetime

router = APIRouter(prefix="/routes", tags=["Routes"])
DESK_NOW = "2026-12-01 00:00:00"


@router.get("/{route_id}/timetable")
def get_timetable(
    route_id: int,
    operator_a: str,
    operator_b: str,
    db: Session = Depends(get_db)
):
    route = db.query(Route).filter(
        Route.id == route_id
    ).first()

    if route is None:
        raise HTTPException(
            status_code=404,
            detail="Route not found"
        )

    trips = db.query(Trip).filter(
        Trip.route_id == route_id,
        Trip.departure_at >= DESK_NOW
    ).all()

    trips_a = sorted(
        [t for t in trips if t.operator == operator_a],
        key=lambda t: t.departure_at
    )

    trips_b = sorted(
        [t for t in trips if t.operator == operator_b],
        key=lambda t: t.departure_at
    )

    merged = merge_sorted(
        trips_a,
        trips_b,
        key=lambda t: t.departure_at
    )

    return [
        {
            "trip_id": t.id,
            "operator": t.operator,
            "departure_at": t.departure_at
        }
        for t in merged
    ]