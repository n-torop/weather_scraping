import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.subheader("Wind")
db_path="weather_scraping.db"

conn= sqlite3.connect(db_path)

query="""
    SELECT *
    FROM weather
"""
df=pd.read_sql_query(query, conn)

conn.close()

df["wind_kmh"] = (df["wind"] * 1.60934).round(1)
filtered_df = df.copy()

measure_unit = st.radio(
    "Choose Measurement System:",
    options=["Imperial (US)", "Metric"],
)

if measure_unit=="Imperial (US)":
    wind_column="wind"
    label_wind="mph"
    temp_column="temp_f"
    label_temp="°F"
else:
    wind_column="wind_kmh"
    label_wind="km/h"
    temp_column="temp_c"
    label_temp="°C"

fig = px.scatter(
    df,
    x=temp_column,
    y=wind_column,
    color=wind_column,
    color_continuous_scale="twilight",
    hover_name="city",
    hover_data=["country"],
    labels={
        temp_column:f"Temperature ({label_temp})",
        wind_column: f"Wind Speed ({label_wind})"
    },
    title="Temperature vs. Wind Speed"
)
fig.update_coloraxes(
    colorbar=dict(
        title=f"Wind Speed ({label_wind})",
        orientation="h",
        y=-0.5,
        x=0.5,
        xanchor="center"
    )
)
st.plotly_chart(fig, use_container_width=True)