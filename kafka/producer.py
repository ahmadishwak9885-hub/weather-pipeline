import json
import time

import oracledb
from api import build_message, fetch_current
from confluent_kafka import Producer

db = oracledb.connect(user="weather", password="Weather_123", dsn="localhost/FREEPDB1")
cities = db.cursor().execute("SELECT city_name, latitude, longitude FROM cities").fetchall()
producer = Producer({"bootstrap.servers": "localhost:9092"})

for _ in range(5):
    for name, lat, lon in cities:
        msg = build_message(name, fetch_current(lat, lon))
        producer.produce("weather", key=name, value=json.dumps(msg))
        print("sent", msg)
    producer.flush()
    time.sleep(60)
