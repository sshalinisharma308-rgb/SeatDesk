from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)

    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=False)

    passenger_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    seats = Column(Integer, nullable=False)

    amount_inr = Column(Integer, nullable=False)

    status = Column(String(20), default="held", nullable=False)

    created_at = Column(String(19), nullable=False)