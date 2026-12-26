from src.config import Settings
from src.extract import fetch_weather_data
from src.transform import transform_weather_data
from src.load import load_weather_data


def main() -> None:
    settings = Settings()

    print("Starting WeatherFlow ETL pipeline...")
    print(f"City: {settings.city}")
    print(f"Coordinates: {settings.latitude}, {settings.longitude}")

    raw_data = fetch_weather_data(settings)
    weather_df = transform_weather_data(raw_data, settings)
    load_weather_data(weather_df, settings.database_path)

    print("ETL completed successfully.")
    print(f"Rows loaded: {len(weather_df)}")
    print(f"Database: {settings.database_path}")


if __name__ == "__main__":
    main()
