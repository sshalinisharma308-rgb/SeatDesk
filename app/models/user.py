from sqlalchemy import Integer, String
from sqlalchemy.orm import mapped_column
from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = mapped_column(Integer, primary_key=True, index=True)
    email = mapped_column(String(255), unique=True, nullable=False)
    password_hash = mapped_column(String(255), nullable=False)
    full_name = mapped_column(String(100), nullable=False)
    role = mapped_column(String(20), default="passenger", nullable=False)