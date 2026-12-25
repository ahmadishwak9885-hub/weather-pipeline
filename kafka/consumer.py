import json
import os
import time

import pandas as pd
from confluent_kafka import Consumer

c = Consumer({"bootstrap.servers": "localhost:9092", "group.id": "parquet-writer",
              "auto.offset.reset": "earliest", "enable.auto.commit": False})
c.subscribe(["weather"])
rows, idle = [], 0

while idle < 15:
    m = c.poll(1.0)
    if m is None:
        idle += 1
        continue
    if m.error():
        raise RuntimeError(m.error())
    idle = 0
    rows.append(json.loads(m.value()))

if rows:
    os.makedirs("data", exist_ok=True)
    path = f"data/weather_{int(time.time())}.parquet"
    pd.DataFrame(rows).to_parquet(path, index=False)
    c.commit(asynchronous=False)  # commit only after the file is saved
    print(path, len(rows))
c.close()
