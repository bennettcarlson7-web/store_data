import os

from dotenv import load_dotenv

load_dotenv()

OPENWEATHERMAP_API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/weather_db"
)
CITY_LIST = ["New York", "London", "Tokyo"]
WEATHER_API_URL = "http://api.openweathermap.org/data/2.5/weather"
