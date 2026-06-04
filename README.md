# Store Weather Data in PostgreSQL

Fetch weather data from the OpenWeatherMap API, process it, and store it in PostgreSQL using SQLAlchemy.

## Prerequisites

- Python 3.10+
- PostgreSQL running locally (or a remote instance)
- An [OpenWeatherMap API key](https://openweathermap.org/api)

## Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Create a PostgreSQL database:

```sql
CREATE DATABASE weather_db;
```

3. Copy the environment template and add your credentials:

```bash
copy .env.example .env
```

Edit `.env`:

```
OPENWEATHERMAP_API_KEY=your_api_key_here
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/weather_db
```

## Run

```bash
python main.py
```

The script fetches weather for **New York**, **London**, and **Tokyo**, then stores each record in the `weather_records` table.

## Database Schema

| Column      | Type     | Description                    |
|-------------|----------|--------------------------------|
| id          | Integer  | Primary key                    |
| city        | String   | City name                      |
| temperature | Float    | Temperature in °C (metric)     |
| description | String   | Weather condition description  |
| timestamp   | DateTime | Observation time from the API  |

## Project Structure

```
├── config.py           # Environment variables and constants
├── database.py         # SQLAlchemy engine and table creation
├── models.py           # WeatherRecord model
├── weather_fetcher.py  # API fetch, parse, and store logic
├── main.py             # Entry point
├── requirements.txt
└── .env.example
```

## Verify Stored Data

```sql
SELECT * FROM weather_records ORDER BY timestamp DESC;
```
