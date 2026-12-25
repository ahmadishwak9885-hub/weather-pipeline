select city, observed_at, temperature_c, humidity_pct, rain_mm
from {{ source('raw', 'silver_weather') }}
