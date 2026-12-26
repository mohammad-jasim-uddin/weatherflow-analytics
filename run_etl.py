from src.config import Settings
<<<<<<< HEAD
=======
from src.cities import CITIES
>>>>>>> 5ea2e751220eabd64d9f9a1e5cea8c92ca667683
from src.extract import fetch_weather_data
from src.transform import transform_weather_data
from src.load import load_weather_data

<<<<<<< HEAD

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

=======
def main() -> None:
    settings = Settings()
    frames = []
    print("Starting WeatherFlow multi-city ETL pipeline...")
    for city in CITIES:
        print(f"Extracting {city['city']}, {city['country']} ({city['continent']})")
        raw = fetch_weather_data(city, settings)
        frames.append(transform_weather_data(raw, city))
    load_weather_data(frames, settings.database_path)
    print(f"ETL completed. Cities: {len(frames)} | Rows: {sum(len(f) for f in frames)} | DB: {settings.database_path}")
>>>>>>> 5ea2e751220eabd64d9f9a1e5cea8c92ca667683

if __name__ == "__main__":
    main()
