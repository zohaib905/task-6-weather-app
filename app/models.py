from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()

class WeatherRecord(Base):
    __tablename__ = "weather_records"

    id = Column(Integer, primary_key=True, index=True)
    city = Column(String, index=True)
    temp_c = Column(Float, nullable=True)
    humidity = Column(Integer, nullable=True)
    wind_speed = Column(Float, nullable=True)
    weather_main = Column(String, nullable=True)
    weather_description = Column(String, nullable=True)
    fetched_at = Column(DateTime, default=datetime.utcnow)
    raw = Column(JSON, nullable=True)
