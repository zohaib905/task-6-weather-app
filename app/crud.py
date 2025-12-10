from sqlalchemy.orm import Session
from app.models import WeatherRecord
from datetime import datetime

def create_weather_record(
    db: Session,
    city: str,
    temp_c: float | None = None,
    humidity: int | None = None,
    wind_speed: float | None = None,
    weather_main: str | None = None,
    weather_description: str | None = None,
    raw: dict | None = None
) -> WeatherRecord:
    record = WeatherRecord(
        city=city.title(),
        temp_c=temp_c,
        humidity=humidity,
        wind_speed=wind_speed,
        weather_main=weather_main,
        weather_description=weather_description,
        fetched_at=datetime.utcnow(),
        raw=raw
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record

def get_latest_record(db: Session, city: str | None = None) -> WeatherRecord | None:
    query = db.query(WeatherRecord)
    if city:
        query = query.filter(WeatherRecord.city.ilike(city))
    return query.order_by(WeatherRecord.fetched_at.desc()).first()

def get_history(db: Session, city: str | None, skip: int, limit: int) -> list[WeatherRecord]:
    query = db.query(WeatherRecord)
    if city:
        query = query.filter(WeatherRecord.city.ilike(city))
    return query.order_by(WeatherRecord.fetched_at.desc()).offset(skip).limit(limit).all()
