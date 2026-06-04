from config import CITY_LIST
from database import init_db
from weather_fetcher import fetch_and_store_city


def main() -> None:
    init_db()
    print(f"Fetching weather for {len(CITY_LIST)} cities...\n")

    for city in CITY_LIST:
        try:
            record = fetch_and_store_city(city)
            print(
                f"{record.city}: {record.temperature}°C, "
                f"{record.description} (stored at {record.timestamp})"
            )
        except Exception as exc:
            print(f"Failed to fetch weather for {city}: {exc}")

    print("\nDone.")


if __name__ == "__main__":
    main()
