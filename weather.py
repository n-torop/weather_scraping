from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options 
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
from selenium.common.exceptions import NoSuchElementException, TimeoutException, WebDriverException
from time import sleep

options=Options()

options = webdriver.ChromeOptions()
# options.add_argument('--headless')
options.add_experimental_option('detach', False)

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
print("Page title:", driver.title)
print("Current URL:", driver.current_url)
print("Open windows:", driver.window_handles)

def get_text(row, xpath):
    try: 
        return row.find_element(By.XPATH, xpath).text
    except NoSuchElementException: 
        return None

def get_attr(row, xpath, attribute):
    try:
        return row.find_element(By.XPATH, xpath
        ).get_attribute(attribute)
    except NoSuchElementException: 
        return None

driver.get('https://www.timeanddate.com/weather/?continent=namerica')

rows=driver.find_elements("xpath", "//tbody/tr[td[contains(@class, 'tad-weather-table__city-cell')]]")
print ("Number of rows", len(rows))



results=[]

for row in rows:
    city=get_text(row, ".//td[contains (@class, 'tad-weather-table__city-cell')]//a[@href]")

    link=get_attr(row, ".//td[contains (@class, 'tad-weather-table__city-cell')]//a[@href]", "href")
    

    country=get_text(row, ".//td[contains (@class, 'tad-weather-table__country-cell')]"
    )

    conditions=get_text(row, ".//span[contains (@class,'tad-weather-table__conditions-text')]"
    )
        # row, ".//td[@class, 'tad-weather-table__condition-cell']"
        # "/div[@class='tad-weather-table__condition-cell-content']"
    #     ".//span[@class, 'tad-weather-table__conditions-text']"
    # )

    temp=get_text(row, ".//td[contains (@class, 'tad-weather-table__temperature-cell')]"
    )

    wind=get_text(row, ".//td[contains (@class,  'tad-weather-table__wind-cell')]"
    )

    time=get_text(row, ".//td[contains (@class, 'tad-weather-table__time-cell')]"
    )

    
    dict_all={"City": city,
            "Country": country,
            "Weather Conditions": conditions,
            "Temperature": temp,
            "Wind": wind,
            "Time": time,
            "Link": link
            }
           
    results.append(dict_all)


df = pd.DataFrame(results)

print (df.head())
print (df.shape)


df.to_csv("weather_data.csv", index=False, header=True)

driver.quit()
