import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    database_path: str = os.getenv("DATABASE_PATH", "data/weather.db")
    latitude: float = float(os.getenv("LATITUDE", "51.5072"))
    longitude: float = float(os.getenv("LONGITUDE", "-0.1276"))
    timezone: str = os.getenv("TIMEZONE", "Europe/London")
    city: str = os.getenv("CITY", "London")
load_dotenv()

@dataclass
class Settings:
    database_path: str = os.getenv("DATABASE_PATH", "data/weather.db")
    forecast_days: int = int(os.getenv("FORECAST_DAYS", "7"))
