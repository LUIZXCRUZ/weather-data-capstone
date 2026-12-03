import sqlite3
from pathlib import Path

import pandas as pd

DB_PATH = Path(__file__).parent / "weather.db"

conn = sqlite3.connect(DB_PATH)

print("Weather database connected successfully!")

cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS weather_data (
        id INTEGER PRIMARY KEY,
        city TEXT NOT NULL,
        temperature INTEGER, 
        weather TEXT, 
        wind TEXT
    )
""")

conn.commit()

print("Weather table created successfully!")

CSV_PATH = Path(__file__).parent / "sample_cleaned_weather.csv"

df = pd.read_csv(CSV_PATH)

print("\nCleaned weather data:")
print(df.head())

for row in df.itertuples(index=False):

    cursor.execute(
        "SELECT id FROM weather_data WHERE city = ?",
        (row.City,)
    )

    if cursor.fetchone() is None:
        cursor.execute("""
            INSERT INTO weather_data
            (city, temperature, weather, wind)
             VALUES (?, ?, ? , ?) 
        """, (
            row.City,
            row.Temperature, 
            row.Weather, 
            row.Wind
        ))

        print(f"{row.City} added successfully!")
    else: 
        print(f"{row.City} already exists.")

conn.commit()

cursor.execute("""
    SELECT city, temperature, weather, wind
    FROM weather_data
    ORDER BY city
""")

weather_records = cursor.fetchall()

print("\nWeather records stored in SQLite:")

for record in weather_records:
    print(record)

conn.close()
print("Database connection closed.")