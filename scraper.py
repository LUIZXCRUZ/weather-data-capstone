import pandas as pd 

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager 

# Task 7: Capstone Project - Weather Data Collection

# Sample weather data is temporarily used to develop and test
# the data cleaning process.
# The recommended website, Timeanddate.com, restricts automated
# data extraction under its terms of use.
# I have contacted the course team for clarification or an
# approved alternative weather data source.
weather_data = [
    {"City": "London", "Temperature": "52°F", "Weather": "Cloudy", "Wind": "8 mph"},
    {"City": "Tokyo", "Temperature": "68°F", "Weather": "Clear", "Wind": "5 mph"},
    {"City": "London", "Temperature": "52°F", "Weather": "Cloudy", "Wind": "8 mph"},
    {"City": "Paris", "Temperature": None, "Weather": "Rain", "Wind": "6 mph"}
]

# Convert weather data into a Pandas DataFrame for cleaning

df = pd.DataFrame(weather_data)

print("Before cleaning:")
print(df)

df = df.drop_duplicates()

print("After removing duplicates:")
print(df)

df = df.dropna(subset=["Temperature"])

print("After removing missing values:")
print(df)

df["Temperature"] = (
    df["Temperature"]
    .str.replace("°F", "", regex=False)
    .astype(int)
)

print("After converting temperatures:")
print(df)
print(df.dtypes)

# Export the cleaned weather data for further analysis

df.to_csv("sample_cleaned_weather.csv", index=False)

print("Cleaned weather data saved successfully!")
