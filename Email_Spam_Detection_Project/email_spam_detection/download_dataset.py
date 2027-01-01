import io
import zipfile
from pathlib import Path

import pandas as pd
import requests

URL = "https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip"
OUTPUT = Path("data/spam.csv")

print("Downloading UCI SMS Spam Collection...")
response = requests.get(URL, timeout=60)
response.raise_for_status()

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    with z.open("SMSSpamCollection") as f:
        rows = []
        for raw_line in f:
            line = raw_line.decode("utf-8", errors="replace").rstrip("\n")
            label, message = line.split("\t", 1)
            rows.append({"label": label, "message": message})

df = pd.DataFrame(rows)
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT, index=False, encoding="utf-8")

print(f"Saved {len(df)} messages to {OUTPUT}")
