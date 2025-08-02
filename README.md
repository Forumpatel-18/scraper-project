## 🚀 Features

- ✅ Scrapes tweets using `snscrape` for hashtags like `#nifty50`, `#sensex`, `#banknifty`, etc.
- ✅ Cleans, deduplicates, and processes tweets
- ✅ Generates signal strength using TF-IDF vectorization
- ✅ Saves output as a `.parquet` file for efficient storage and analysis

---

## 📂 Project Structure

web-scraper/
├── data/ # Processed tweet data (Parquet file)
├── src/ # Core logic
│ ├── scraper.py # Scrapes tweets using snscrape
│ ├── processor.py # Cleans and normalizes tweet text
│ ├── storage.py # Saves DataFrame to Parquet
│ └── analysis.py # Signal scoring with TF-IDF
├── main.py # Project entry point
├── requirements.txt # Python dependencies
└── README.md # This file
