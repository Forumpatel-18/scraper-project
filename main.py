import os

# import certifi

import certifi
os.environ['SSL_CERT_FILE'] = certifi.where()

print(f"path:{certifi.where()}")

from src.scrapper import collect_tweets
from src.processor import clean_and_normalize
from src.storage import save_to_parquet

hashtags = ["nifty50", "sensex", "intraday", "banknifty"]

print("📥 Collecting tweets...")
raw_data = collect_tweets(hashtags)

print(f"✅ Collected {len(raw_data)} tweets")

print("🧼 Cleaning and processing...")
df = clean_and_normalize(raw_data)

print("💾 Saving to Parquet...")
save_to_parquet(df)

print("✅ Done.")

