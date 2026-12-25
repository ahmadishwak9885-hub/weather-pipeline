import requests
from fivetran_connector_sdk import Connector
from fivetran_connector_sdk import Operations as op

CITIES = {"Bengaluru": (12.9716, 77.5946), "Hyderabad": (17.385, 78.4867), "Chennai": (13.0827, 80.2707)}


def schema(configuration):
    return [{"table": "weather_hourly", "primary_key": ["city", "observed_at"]}]


def update(configuration, state):
    for city, (lat, lon) in CITIES.items():
        r = requests.get("https://api.open-meteo.com/v1/forecast", timeout=30, params={
            "latitude": lat, "longitude": lon, "past_days": int(configuration["past_days"]),
            "forecast_days": 1, "hourly": "temperature_2m,relative_humidity_2m,precipitation"})
        r.raise_for_status()
        h = r.json()["hourly"]
        for i, t in enumerate(h["time"]):
            op.upsert(table="weather_hourly", data={
                "city": city, "observed_at": t,
                "temperature_c": h["temperature_2m"][i],
                "humidity_pct": h["relative_humidity_2m"][i],
                "rain_mm": h["precipitation"][i]})
    op.checkpoint(state)


connector = Connector(update=update, schema=schema)
