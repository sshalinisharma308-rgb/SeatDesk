from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base


class Trip(Base):
    __tablename__ = "trips"

    id = Column(Integer, primary_key=True, index=True)

    route_id = Column(
        Integer,
        ForeignKey("routes.id"),
        nullable=False
    )

    operator = Column(String(50), nullable=False)

    departure_at = Column(String(19), nullable=False)

    bus_type = Column(String(20), nullable=False)

    fare_inr = Column(Integer, nullable=False)

    total_seats = Column(Integer, nullable=False)