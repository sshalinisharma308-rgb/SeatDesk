from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base


class Ledger(Base):
    __tablename__ = "ledger"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False)
    entry_type = Column(String(10), nullable=False)
    amount_inr = Column(Integer, nullable=False)