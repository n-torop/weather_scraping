import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px


db_path="weather_scraping.db"

conn= sqlite3.connect(db_path)

query="""
    SELECT *
    FROM weather
"""
df=pd.read_sql_query(query, conn)

conn.close()

filtered_df = df.copy()
# st.title("")
st.subheader("Temperature")


unit = st.radio(
    "Choose a Temperature Unit:",
    options=["Fahrenheit", "Celsius"],
)

if unit=="Fahrenheit":
    temp_column="temp_f"
else:
    temp_column="temp_c"


#### Average Temperature By country
country_avg = (filtered_df.groupby("country")[temp_column].mean().reset_index())
if unit=="Celsius":
    cold_limit=20
else:
    cold_limit=68

country_avg["temp_category"] = country_avg[temp_column].apply(
    lambda x: "Cold" if x < cold_limit else "Warm"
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
    labels={"country": "Countries", temp_column: "Temperature"},
    title="Average Temperature by Country"

)
st.plotly_chart(fig, use_container_width=True)

####Top coldest/hottest cities in a chosen country


st.subheader("City Temp Comparison (by Country)")
city_option = st.radio(
    "Show Cities:",
    options=["Hottest", "Coldest"],
)
countries = sorted(df["country"].dropna().unique())

country_options=countries
usa_index=countries.index("USA")

selected_country = st.selectbox("Pick a country", countries, index=usa_index) 

country_df=filtered_df[filtered_df["country"]==selected_country]

heading_city=''
if city_option=="Hottest":
    city_data=country_df.sort_values(temp_column, ascending=False).head(10)
    heading_city=f"Top 10 Hottest Cities in {selected_country}"
    bar_color="#9C250D"
else:
    city_data=country_df.sort_values(temp_column, ascending=True).head(10)
    heading_city=f"Top 10 Coldest Cities in {selected_country}"
    bar_color="#467BCB"



fig_city = px.bar(
    city_data,
    x=temp_column,
    y="city", 
    orientation="h",
    # color_discrete_sequence=[bar_color],
    labels={"city": "City", temp_column: "Temperature"},
    title=heading_city

)
fig_city.update_traces(marker_color=bar_color)

fig_city.update_yaxes(autorange="reversed")
st.plotly_chart(fig_city, use_container_width=True)


