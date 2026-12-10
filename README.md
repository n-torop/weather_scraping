# weather_scraping
##this project webscraps the Weather Website (https://www.timeanddate.com/weather/?continent=namerica) and is organazedin 2 main Python files. 

Step 1: Install dependencies
<!-- Dependencies for the project: -->
attrs==26.1.0
certifi==2026.11.20
charset-normalizer==3.5.3
h11==0.16.0
idna==3.21
numpy==2.5.5
outcome==1.3.0.post0
packaging==26.4
pandas==3.1.2
PySocks==1.7.1
python-dateutil==4.0.0
python-dotenv==1.2.4
requests==2.34.2
selenium==4.54.0
sniffio==1.3.1
sortedcontainers==2.4.0
trio==0.35.0
trio-websocket==0.12.2
typing_extensions==4.16.0
tzdata==2026.6
urllib3==2.8.0
webdriver-manager==4.1.2
websocket-client==1.9.2
wsproto==1.3.2

Step 2: Scrape the website with the help of weather.py and load the data into a new csv file. 

Step 3: Run cleaning_data.py to clean up the data. The program loads the data from the csv file into a dataframe and goes over columns to see if values are missing.

