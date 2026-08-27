from datetime import datetime, timedelta
from sqlalchemy import (Column, Integer, String, ForeignKey, Boolean,
                        create_engine, DateTime, Float, Text, UniqueConstraint)
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("postgresql://postgres:safarov2@localhost:5432/postgres", echo=True)

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    hashed_password = Column(String(200), nullable=False)
    full_name = Column(String(100))
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    otp_id=Column(Integer,ForeignKey('otpcodes.id'))


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    description = Column(String(255))


class Place(Base):
    __tablename__ = "places"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    city = Column(String(50), nullable=False)
    address = Column(String(255))
    latitude = Column(Float)
    longitude = Column(Float)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    average_rating = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.now)


class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)
    place_id = Column(Integer, ForeignKey("places.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    rating = Column(Integer, nullable=False)
    comment = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    __table_args__ = (UniqueConstraint("user_id", "place_id", name="uq_user_place"),)


class OTP(Base):
    __tablename__ = "otpcodes"

    id = Column(Integer, primary_key=True)
    code = Column(String(6), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    expiration_time = Column(DateTime, default=lambda: datetime.now() + timedelta(minutes=3))
    is_used=Column(Boolean, default=False)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

