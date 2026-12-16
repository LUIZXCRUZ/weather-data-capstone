# weather-data-capstone

## Project Overview

This project will explore weather conditions across cities around the world

## Goals of Project
- Collect weather data using Python and Selenium 
- Clean and organize the data using Pandas 
- Save the dataset as a CSV file. 
- Analyze temperature, weather conditions, and wind speed. 

## Data Fields
- City 
- Temperature
- Weather Conditions
- Wind Speed

## Weather Insights Dashboard 

This project uses python, pandas, sqlite3, plotly, and streamlit to analyze and visualize weather data.

### Dashboard Features Included

- Compare temperatures between cities.
- Compare wind speeds. 
- Explore the distribution of weather conditions. 
- Filter visualizations using city selections. 

### Project Files 

- scraper.py: Creates and cleans the sample weather dataset. 
- sample_cleaned_weather.csv: Cleaned weather observations. 
- weather_db.py: Loads cleaned data into SQLite. 
- weather.db: SQLite database containing weather records. 
- streamlit_app.py: Interactive Streamlit dashboard. 

### Installation 

1. Clone the repository 
2. Create and activate a Python virtual environment. 
3. Install depedencies: 
    - python -m pip install -r requirements.txt
    (include all dependencies needed)

### Running the Project

To generate the sample CSV: 
    python scraper.py

To load the data into SQLite:
    python weather_db.py

To launch the dashboard: 
    python -m streamlit run streamlit_app.py

The dashboard should open at https://localhost:8501. 

### Current Data Limitations 

The current dataset uses sample observations for London and Tokyo rather than live scraped weather data. 

The dashboard shows SQLite integration, data visualization, and interactive filtering. 

## Dashboard Preview

![Weather Data Dashboard](dashboard.png) 