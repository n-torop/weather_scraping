import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="My Multi-Page App", layout="wide")

home_page = st.Page("views/home.py", title="Home", icon="🏛️", default=True)
temperature_page = st.Page("views/temperature.py", title="Average Temperature", icon="🌡️")
wind_page = st.Page("views/wind.py", title="Wind", icon="💨")
pg = st.navigation({
    "Main": [home_page],
    "Charts": [temperature_page, wind_page]
    
})
# st.sidebar.markdown("---")
# st.sidebar.write("Global Filter")
# user_role = st.sidebar.selectbox("Role", ["Viewer", "Admin"])
pg.run()






