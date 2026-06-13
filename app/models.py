from sqlalchemy import Boolean, Column, Date, Integer, String, Text

from app.database import Base


class Volunteer(Base):
    """Store volunteer profile and participation details."""

    __tablename__ = "volunteers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    phone = Column(String(30), nullable=False)
    city = Column(String(100), index=True, nullable=False)
    skills = Column(Text, nullable=False)
    joined_date = Column(Date, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)


class Admin(Base):
    """Store administrator login credentials."""

    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
