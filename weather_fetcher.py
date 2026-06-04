from datetime import datetime, timezone

import requests

from config import OPENWEATHERMAP_API_KEY, WEATHER_API_URL
from database import SessionLocal
from models import WeatherRecord


def fetch_weather(city: str) -> dict:
    if not OPENWEATHERMAP_API_KEY:
        raise ValueError(
            "OPENWEATHERMAP_API_KEY is not set. Copy .env.example to .env and add your key."
        )

    response = requests.get(
        WEATHER_API_URL,
        params={"q": city, "appid": OPENWEATHERMAP_API_KEY, "units": "metric"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


def parse_weather_data(city: str, data: dict) -> WeatherRecord:
    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]
    api_timestamp = datetime.fromtimestamp(data["dt"], tz=timezone.utc).replace(
        tzinfo=None
    )

    return WeatherRecord(
        city=city,
        temperature=temperature,
        description=description,
        timestamp=api_timestamp,
    )


def store_weather_record(record: WeatherRecord) -> WeatherRecord:
    session = SessionLocal()
    try:
        session.add(record)
        session.commit()
        session.refresh(record)
        return record
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def fetch_and_store_city(city: str) -> WeatherRecord:
    data = fetch_weather(city)
    record = parse_weather_data(city, data)
    return store_weather_record(record)
