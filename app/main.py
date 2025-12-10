from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from apscheduler.schedulers.background import BackgroundScheduler

from app.database import SessionLocal, engine, Base
from app.models import WeatherRecord
from app.schemas import WeatherOut
from app.crud import create_weather_record, get_latest_record, get_history
from app.openweather_client import fetch_weather_for_city
from app.config import settings

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Live Weather Fetcher & Storage Service")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

#------------- API ENDPOINTS ----------------#

@app.get("/weather/live", response_model=WeatherOut)
def get_live_weather(city: str | None = None, db: Session = Depends(get_db)):
    city_name = city or settings.WEATHER_CITY
    try:
        raw = fetch_weather_for_city(city_name)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    main = raw.get("main", {})
    wind = raw.get("wind", {})
    weather_list = raw.get("weather", [])

    record = create_weather_record(
        db,
        city=raw.get("name", city_name),
        temp_c=main.get("temp"),
        humidity=main.get("humidity"),
        wind_speed=wind.get("speed"),
        weather_main=weather_list[0].get("main") if weather_list else None,
        weather_description=weather_list[0].get("description") if weather_list else None,
        raw=raw
    )
    return record


@app.get("/weather/latest", response_model=WeatherOut)
def get_latest_weather(city: str | None = None, db: Session = Depends(get_db)):
    record = get_latest_record(db, city)
    if not record:
        raise HTTPException(status_code=404, detail="No weather data found")
    return record


@app.get("/weather/history", response_model=List[WeatherOut])
def get_weather_history(
    city: str | None = None,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * page_size
    return get_history(db, city, skip, page_size)


#-------------- SCHEDULER FUNCTION ----------------#

def scheduled_fetch_weather():
    print("⏳ Scheduler running...")
    db = SessionLocal()
    try:
        fetch_city = settings.WEATHER_CITY
        raw = fetch_weather_for_city(fetch_city)

        main = raw.get("main", {})
        wind = raw.get("wind", {})
        weather_list = raw.get("weather", [])

        create_weather_record(
            db,
            city=raw.get("name", fetch_city),
            temp_c=main.get("temp"),
            humidity=main.get("humidity"),
            wind_speed=wind.get("speed"),
            weather_main=weather_list[0].get("main") if weather_list else None,
            weather_description=weather_list[0].get("description") if weather_list else None,
            raw=raw
        )
        print("✅ Weather auto-updated by scheduler.")
    except Exception as e:
        print("❌ Scheduler fetch failed:", e)
    finally:
        db.close()


#-------------- START SCHEDULER ON FASTAPI STARTUP ----------------#

scheduler = BackgroundScheduler()

@app.on_event("startup")
def start_scheduler():
    print("🚀 Starting APScheduler...")
    scheduler.add_job(scheduled_fetch_weather, "interval", minutes=30)
    scheduler.start()
    print("✅ Scheduler Started Successfully!")

@app.on_event("shutdown")
def shutdown_scheduler():
    scheduler.shutdown()
