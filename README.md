# weather_scraping
##this project scrapes the Weather Website (https://www.timeanddate.com/weather/?continent=namerica) to getweather from North American countires with the help of Selenium, cleans the data, saves it to a dataframe and SQLite, and, finally, demonstrates the data in Streamlit.

Step 1: Install dependencies
<!-- Dependencies for the project: -->
run in your terminal to install dependancies

pip install -r requirements.txt


Step 2: Scrape the website with the help of weather.py and load the data into a new csv file. 

Step 3: Run cleaning_data.py to clean up the data. The program loads the data from the csv file into a dataframe and goes over columns to see if values are missing. Then it creates a SQLite database and performs queries like mean temperature etc. 

Step 4: Visualization in Streamlit
To start run (Streamlit visualization opens in your browser)

streamlit run streamlit_app.py


The streamlit dashboard has a home page with all weather data table(home.py) and pages with charts (temperature.py and wind.py) stored in folder views. The main organizing file is streamlit_app.py
![App Demo](./images/demo.png)
![App Demo](./images/demo2.png)
![App Demo](./images/demo3.png)

In the dashboard depending on the page and chart you can pick measurement system, and/or country to see different data presented.