from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column
from app.database.connection import Base


class Route(Base):
    __tablename__ = "routes"

    id = mapped_column(Integer, primary_key=True, index=True)
    origin = mapped_column(String(50), nullable=False)
    destination = mapped_column(String(50), nullable=False)
    distance_km = mapped_column(Integer, nullable=False)