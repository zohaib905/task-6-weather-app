from pydantic import BaseModel
from typing import Optional, Any
from datetime import datetime

class WeatherOut(BaseModel):
    id: int
    city: str
    temp_c: Optional[float] = None
    humidity: Optional[int] = None
    wind_speed: Optional[float] = None
    weather_main: Optional[str] = None
    weather_description: Optional[str] = None
    fetched_at: datetime
    raw: Any

    model_config = {
        "from_attributes": True
    }
