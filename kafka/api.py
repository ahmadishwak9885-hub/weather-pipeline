import requests

URL = "https://api.open-meteo.com/v1/forecast"
FIELDS = "temperature_2m,relative_humidity_2m,precipitation"


def fetch_current(lat, lon):
    r = requests.get(URL, params={"latitude": lat, "longitude": lon, "current": FIELDS}, timeout=30)
    r.raise_for_status()
    return r.json()["current"]


def build_message(city, current):
    return {
        "city": city,
        "observed_at": current["time"],
        "temperature_c": float(current["temperature_2m"]),
        "humidity_pct": float(current["relative_humidity_2m"]),
        "rain_mm": float(current["precipitation"]),
    }
