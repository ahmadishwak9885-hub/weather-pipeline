import glob

import anthropic
import pandas as pd

df = pd.concat(map(pd.read_parquet, glob.glob("data/*.parquet")))
summary = (f"{df.describe().to_string()}\nNulls:\n{df.isna().sum()}\n"
           f"Duplicates: {df.duplicated(['city', 'observed_at']).sum()}")
reply = anthropic.Anthropic().messages.create(
    model="claude-sonnet-5-6", max_tokens=500,
    messages=[{"role": "user", "content": "List data quality risks in this weather data summary:\n" + summary}])
print("".join(b.text for b in reply.content if b.type == "text"))
