from sqlalchemy import Column, Integer, String
from app.database.connection import Base


class Route(Base):
    __tablename__ = "routes"

    id = Column(Integer, primary_key=True, index=True)
    origin = Column(String(50), nullable=False)
    destination = Column(String(50), nullable=False)
    distance_km = Column(Integer, nullable=False)