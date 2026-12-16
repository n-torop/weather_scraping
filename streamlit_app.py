import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px



st.title ("Weather Around North America")
st.code ("Explore weather conditions, wind speeds for cities in North America (F/C)", language='python')

db_path="weather_scraping.db"

conn= sqlite3.connect("db_path")

query="""
    SELECT *
    FROM weather
"""
df=pd.read_sql_query(query, conn)

conn.close()

filtered_df = df.copy()

st.subheader("Weather Data")
st.sidebar.header("Filter Options")

unit = st.radio(
    "Choose a Temperature Unit:",
    options=["Fahrenheit", "Celsius"],
)

if unit=="Fahrenheit":
    temp_column="temp_f"
else:
    temp_column="temp_c"

####Choosing countries
countries = sorted(df["country"].dropna().unique())

country_options=["All Countries"]+countries

selected_countries = st.multiselect(
    "Choose Countries:",
    options=country_options,
    key=["All Countries"]
)

if selected_countries and "All Countries" not in selected_countries:
    filtered_df = filtered_df[
        filtered_df["country"].isin(selected_countries)
    ]

###Temp Slider
min_temp = df[temp_column].min()
max_temp = df[temp_column].max()
temp_range=st.slider("Choose Temperature Range:", min_value=min_temp, max_value=max_temp, value=(min_temp, max_temp))

filtered_df = filtered_df[
    filtered_df[temp_column].between(temp_range[0], temp_range[1])
]

###Wind Slider

min_wind = df['wind'].min()
max_wind = df['wind'].max()
wind_range=st.slider("Choose Wind Range:", min_value=min_wind, max_value=max_wind, value=(min_wind, max_wind))

filtered_df = filtered_df[
    filtered_df['wind'].between(wind_range[0], wind_range[1])
]



##DF
st.subheader(f"Showing Temperature in {unit}")


st.dataframe(filtered_df, column_order=("city", "country",  'conditions', temp_column, 'wind'), width=1500, height=400)

country_avg = (filtered_df.groupby("country")[[temp_column, 'temp_c']].mean().reset_index())
country_avg["temp_category"] = country_avg[temp_column].apply(
    lambda x: "Cold" if x < 20 else "Warm"
)
fig = px.bar(
    country_avg,
    x="country",
    y=temp_column, 
    color="temp_category",
    color_discrete_map={
        "Cold": "#467BCB",
        "Warm": "#9C250D"
    },
    labels={"contry": "Countries", temp_column: "Temperature"},
    title="Average Temperature by Country"

)
st.plotly_chart(fig, use_container_width=True)


