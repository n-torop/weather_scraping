import pandas as pd
import sqlite3

mf=pd.read_csv("weather_data.csv")
df=mf.copy()
# print ("First rows: ")
# print (df.head(5))

# print ("Dimensions: ")
# print (df.shape)
# print ("Types: ")
# print (df.dtypes)
# print ("Number of missing values: ")
# print (df.isna().sum())
# print ("Duplicates ")
# print (df.duplicated().sum())

# print ("conditions: ")
# print (df["Weather Conditions"])

#########Before cleaning:
####No duplicates, were found. Initial assessment of types: all strings. Make up: [133 rows x 7 columns]. Initial difficulty was that no weather conditions were being saved.

# print ("Temp:")
# print (df["Temperature"])
# print ("Wind:")
# print (df["Wind"])


df["Temperature"]=df["Temperature"].str.strip(" °F")
print (df["Temperature"])

df["Wind"]=df["Wind"].str.strip(" mph")
print (df["Wind"])

df["Temperature"] = pd.to_numeric(df["Temperature"], errors="coerce").astype("Int64")
df["Wind"] = pd.to_numeric(df["Wind"], errors="coerce").astype("Int64")
print (df["Temperature"].dtype)
print (df["Wind"].dtype)
print(pd.api.types.is_integer_dtype(df["Temperature"])) 
print(pd.api.types.is_integer_dtype(df["Wind"]))

print (df["Temperature"].isna().sum())

print (df["Wind"].isna().sum())
print (df.loc[df.isna().any(axis=1), df.isna().any(axis=0)]
)

print ("The missing value in original dataframe:\n ", mf["Wind"].iloc[83])


##### The columns Wind and Temperature were stripped of addtional characters, converted to Int64 type and checked for NaN values after coerce being used.There was one missing value found in "WInd" which in the original dataframe was corresponds to  "? Not available" and therefore can't be turned into an integer.

df=df.rename(columns={"Wind": "wind", "Weather Conditions": "conditions", "Country" : "country", "City": "city", "Temperature": "temp_f", "Time": "time", "Link": "link"})

print(df.columns.tolist())

df["temp_c"]=((df["temp_f"]-32)*5/9).round(1)
print (df["temp_c"].head(5))

##for the future convenience of SQL I decided to rename columns with all lower characters. I also added a column with temperature in Celcius. 


db_path="weather_scraping.db"

conn= sqlite3.connect("db_path")
df.to_sql("weather", conn, if_exists="replace", index=False)
result = pd.read_sql_query("SELECT * FROM weather", conn)
print(result)
##Created a SQL database with cleaned data

with sqlite3.connect(db_path) as conn:
    cursor=conn.cursor()
    cursor.execute("PRAGMA table_info(weather)")
    for column in cursor.fetchall():
        print(column)

###Check database structure ([133 rows x 8 columns])

cursor.execute("""SELECT COUNT(*) FROM weather""")
print ("Total records: ", cursor.fetchone()[0])

##Verify the number of records in the dataset (Total records:  133)

cursor.execute("""SELECT city, country, wind FROM weather WHERE wind IS NULL""")
print (cursor.fetchall())
##Check for missing values. One is found: [('New York', 'USA', None)].

cursor.execute("""SELECT link, COUNT(*) AS occurrences FROM weather GROUP BY link HAVING COUNT(*) > 1""")
print(cursor.fetchall())

##Checking duplicates: None was found.

# cursor.execute("""SELECT city, temp_c FROM weather WHERE temp_c >25 ORDER BY temp_c DESC""")
# for column in cursor.fetchall():
#     print(column)

###Fetch temperature records and the respective cities where temperature in C is more than 25 (i.e. warm and the  warmest ones). Sort in descending order. 

# cursor.execute(
query="""
    SELECT
        (SELECT city FROM weather ORDER BY temp_f ASC LIMIT 1) AS coldest_city, MIN(temp_f) AS min_temp, 
        (SELECT city FROM weather ORDER BY temp_f DESC LIMIT 1) AS hottest_city, MAX(temp_f) AS max_temp,
        (SELECT city FROM weather ORDER BY wind ASC LIMIT 1) AS lowest_wind_city, MIN(wind) AS min_wind, 
        (SELECT city FROM weather ORDER BY wind DESC LIMIT 1) AS highest_wind_city, MAX(wind) AS max_wind
    FROM weather"""
pd.set_option("display.max_columns", None)
print(pd.read_sql_query(query, conn))

###Use subqueries to find the hottest and the coldest cities, highest and lowest wind cities 

query="""
    SELECT country, COUNT(*) AS number_cities, 
    ROUND(AVG(temp_f), 1) AS avg_temp_f, 
    MIN(temp_f) AS min_temp_f, 
    MAX(temp_f) AS max_temp_f
    FROM weather
    GROUP BY country
    ORDER BY avg_temp_f ASC
"""

print(pd.read_sql_query(query, conn))

###Calculate number of cities in a country available, average temp_f, min and max temperature (F) and order it by ascending.





conn.close()




df.to_csv("weather_cleaned.csv", index=False)

##Created a csv with cleaned data


# with sqlite3.connect(db_path) as conn:
#     conn.execute("PRAGMA foreign_keys = 1")

#     cursor=conn.cursor()