from datetime import datetime, timezone

import pandas as pd

from src.config import Settings


def transform_weather_data(raw_data: dict, settings: Settings) -> pd.DataFrame:
    """Transform Open-Meteo JSON into a clean analytical DataFrame."""

    daily = raw_data.get("daily", {})

    required_fields = [
        "time",
        "temperature_2m_max",
        "temperature_2m_min",
        "precipitation_sum",
        "wind_speed_10m_max",
    ]

    missing_fields = [field for field in required_fields if field not in daily]
    if missing_fields:
        raise ValueError(f"Missing fields in API response: {missing_fields}")

    df = pd.DataFrame(
        {
            "date": daily["time"],
            "temperature_max_c": daily["temperature_2m_max"],
            "temperature_min_c": daily["temperature_2m_min"],
            "precipitation_mm": daily["precipitation_sum"],
            "wind_speed_max_kmh": daily["wind_speed_10m_max"],
        }
    )

    df["city"] = settings.city
    df["latitude"] = settings.latitude
    df["longitude"] = settings.longitude
    df["timezone"] = settings.timezone

    df["date"] = pd.to_datetime(df["date"]).dt.date.astype(str)

    numeric_columns = [
        "temperature_max_c",
        "temperature_min_c",
        "precipitation_mm",
        "wind_speed_max_kmh",
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["avg_temp_c"] = (
        df["temperature_max_c"] + df["temperature_min_c"]
    ) / 2

    df["temperature_range_c"] = (
        df["temperature_max_c"] - df["temperature_min_c"]
    )

    df["is_rainy_day"] = df["precipitation_mm"].fillna(0).gt(0).astype(int)
    df["loaded_at_utc"] = datetime.now(timezone.utc).isoformat()

    ordered_columns = [
        "date",
        "city",
        "latitude",
        "longitude",
        "timezone",
        "temperature_max_c",
        "temperature_min_c",
        "avg_temp_c",
        "temperature_range_c",
        "precipitation_mm",
        "wind_speed_max_kmh",
        "is_rainy_day",
        "loaded_at_utc",
    ]

    return df[ordered_columns]
