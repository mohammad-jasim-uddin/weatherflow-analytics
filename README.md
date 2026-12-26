<<<<<<< HEAD
# WeatherFlow Analytics — End-to-End ETL & Dashboard Project

WeatherFlow Analytics is a complete Python → SQL → Dashboard project.  
It extracts real-world weather data from the Open-Meteo API, transforms the JSON response using Pandas, loads the cleaned data into SQLite, and visualises weather insights in a Streamlit dashboard.

## Skills Demonstrated

- Python programming
- ETL pipeline development
- REST API integration
- JSON data processing
- Data cleaning and transformation
- SQL and SQLite database design
- Analytical SQL queries
- Streamlit dashboard development
- Plotly visualisation
- GitHub-ready project structure

## Data Source

This project uses the Open-Meteo Forecast API.

Open-Meteo is free for non-commercial use and does not require an API key.

Default city: London, United Kingdom

## Project Architecture

```text
Open-Meteo API
      ↓
Python Extract
      ↓
Pandas Transform
      ↓
SQLite Load
      ↓
SQL Queries
      ↓
Streamlit Dashboard
```

## Folder Structure

```text
weatherflow-analytics/
│
├── app.py
├── run_etl.py
├── requirements.txt
├── README.md
├── .env.example
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── analytics.py
│
├── sql/
│   └── queries.sql
│
├── data/
│   └── weather.db
│
└── screenshots/
```

## Setup Instructions

### 1. Create virtual environment

```bash
python -m venv venv
```

### 2. Activate virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the ETL pipeline

```bash
python run_etl.py
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

## What the ETL Does

### Extract

Fetches daily forecast data from Open-Meteo API:

- Maximum temperature
- Minimum temperature
- Precipitation
- Maximum wind speed

### Transform

Cleans and reshapes the API JSON response into a Pandas DataFrame.

It also creates extra analytical columns:

- Average temperature
- Rain flag
- Temperature range
- Load timestamp

### Load

Stores the cleaned dataset in SQLite table:

```sql
weather_daily
```

## Example SQL KPIs

```sql
SELECT 
    city,
    ROUND(AVG(avg_temp_c), 2) AS avg_temperature,
    ROUND(SUM(precipitation_mm), 2) AS total_precipitation,
    ROUND(AVG(wind_speed_max_kmh), 2) AS avg_wind_speed
FROM weather_daily
GROUP BY city;
```

## Dashboard Features

The Streamlit dashboard includes:

- KPI cards
- Temperature trend chart
- Precipitation bar chart
- Wind speed line chart
- SQL-based summary table
- Raw data explorer

## CV Description

**WeatherFlow Analytics — End-to-End ETL & Dashboard Project**  
Built a full ETL pipeline using Python, Pandas, SQL, SQLite, and Streamlit. Extracted real-time weather data from Open-Meteo API, cleaned and transformed JSON data, stored it in a relational database, wrote SQL queries for KPIs, and created an interactive dashboard to visualise temperature, rainfall, and wind-speed trends.

## Future Improvements

- Add historical weather API ingestion
- Add multiple cities
- Deploy dashboard to Streamlit Cloud
- Add PostgreSQL support
- Add automated scheduled ETL
- Add Docker support
=======
# WeatherFlow Analytics — Multi-City End-to-End ETL & Dashboard Project

A complete Python → SQL → Dashboard project using Open-Meteo weather data for 10 global cities across Europe, Asia, Africa, North America, South America, and Oceania.

## Cities Included

London, Paris, New York, Toronto, Dhaka, Dubai, Tokyo, Sydney, Cape Town, and Sao Paulo.

## Skills Demonstrated

Python, Pandas, REST API integration, ETL, SQL, SQLite, Streamlit, Plotly, dashboarding, country-level analytics, continent-level analytics, analytics storytelling.

## Architecture

```text
Open-Meteo API → Python Extract → Pandas Transform → SQLite Load → SQL Queries → Streamlit Dashboard
```

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate # Mac/Linux
pip install -r requirements.txt
python run_etl.py
streamlit run app.py
```

## Dashboard Features

- Continent, country, and city filters
- KPI cards
- City temperature comparison
- Continent temperature comparison
- Rainfall comparison
- Wind speed trend
- SQL summary tables
- Raw data explorer


**WeatherFlow Analytics — Multi-City End-to-End ETL & Dashboard Project**  
Built a full ETL pipeline using Python, Pandas, SQL, SQLite, and Streamlit. Extracted multi-city weather data from Open-Meteo API across Europe, Asia, Africa, North America, South America, and Oceania. Cleaned and transformed JSON data, stored city, country, and continent-level records in a relational database, wrote SQL queries for KPIs, and created an interactive dashboard to compare temperature, rainfall, and wind-speed trends across global cities.
# WeatherFlowAnalytics-
>>>>>>> 5ea2e751220eabd64d9f9a1e5cea8c92ca667683
