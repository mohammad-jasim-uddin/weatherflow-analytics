-- WeatherFlow Analytics SQL Queries

-- 1. Full weather dataset
SELECT *
FROM weather_daily
ORDER BY city, date;

-- 2. City-level KPI summary
SELECT
    city,
    ROUND(AVG(avg_temp_c), 2) AS avg_temperature_c,
    ROUND(SUM(precipitation_mm), 2) AS total_precipitation_mm,
    ROUND(AVG(wind_speed_max_kmh), 2) AS avg_wind_speed_kmh,
    COUNT(*) AS total_days
FROM weather_daily
GROUP BY city;

-- 3. Rainy days
SELECT
    city,
    COUNT(*) AS rainy_days
FROM weather_daily
WHERE is_rainy_day = 1
GROUP BY city;

-- 4. Hottest day
SELECT
    city,
    date,
    temperature_max_c
FROM weather_daily
ORDER BY temperature_max_c DESC
LIMIT 1;

-- 5. Coldest day
SELECT
    city,
    date,
    temperature_min_c
FROM weather_daily
ORDER BY temperature_min_c ASC
LIMIT 1;

-- 6. Daily weather trend
SELECT
    date,
    city,
    avg_temp_c,
    precipitation_mm,
    wind_speed_max_kmh
FROM weather_daily
ORDER BY date;
