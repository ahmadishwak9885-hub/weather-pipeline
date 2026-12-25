import sys

sys.path.insert(0, "kafka")
from api import build_message


def test_build_message():
    current = {"time": "2026-12-25T10:00", "temperature_2m": 25,
               "relative_humidity_2m": 60, "precipitation": 0}
    msg = build_message("Bengaluru", current)
    assert msg["city"] == "Bengaluru"
    assert msg["temperature_c"] == 25.0
