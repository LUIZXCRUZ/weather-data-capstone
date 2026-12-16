import streamlit as st 
import pandas as pd 
import sqlite3 
from pathlib import Path
import plotly.express as px 

st.set_page_config(
    page_title = "Weather Insights",
    page_icon = "🌦️",
    layout = "wide"
)

st.title("🌦️ Weather Insights Dashboard")
st.write("Explore weather information stored in SQLite.")

DB_PATH = Path(__file__).parent / "weather.db"

with sqlite3.connect(DB_PATH) as conn:
    df = pd.read_sql_query(
        "SELECT city, temperature, weather, wind FROM weather_data",
        conn
    )

st.subheader("Weather Observations")
st.dataframe(df, use_container_width=True)

st.subheader("🌡️ Temperature by City")

selected_cities = st.multiselect(
    "Select cities:",
    options=df["city"].unique(),
    default=df["city"].unique()
)

filtered_df = df[df["city"].isin(selected_cities)]

if not filtered_df.empty:
    fig = px.bar(
        filtered_df, 
        x="city",
        y="temperature",
        color="city",
        title="Temperature Comparison",
        labels={
            "city": "City",
            "temperature": "Temperature (°F)"
        }
    )

    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("Please select at least one city.")

filtered_df = filtered_df.copy()

filtered_df["wind_mph"] = pd.to_numeric(
    filtered_df["wind"].str.replace(" mph", "", regex=False),
    errors="coerce"    
)

st.subheader("💨 Wind Speed by City")

if not filtered_df.empty:
    wind_fig = px.bar(
        filtered_df, 
        x="city",
        y="wind_mph",
        title="Wind Speed Comparison",
        labels={
            "city": "City",
            "wind_mph": "Wind Speed (mph)"
        }
    )

    st.plotly_chart(wind_fig, use_container_width=True)
else:
    st.info("Select a city to view wind speeds.")


st.subheader("☁️ Weather Conditions")

if not filtered_df.empty:

    weather_counts = (
        filtered_df.groupby("weather")
        .size()
        .reset_index(name="observations")
    )

    weather_fig = px.pie(
        weather_counts,
        names="weather",
        values="observations",
        color="weather",
        color_discrete_map={
            "Cloudy": "#1D4ED8",
            "Clear": "#EA580C", 
            "Rain": "#0F766E"
        },
        title="Distribution of Weather Conditions"
    )

    weather_fig.update_traces(
        textinfo="label+percent",
        textposition="outside",
        marker=dict(line=dict(color="white", width=2))
    )

    st.plotly_chart(weather_fig, use_container_width=True)

else:
    st.info("Select a city to view weather conditions.")