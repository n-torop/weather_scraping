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

##
##### The columns Wind and Temperature were stripped of addtional characters, converted to Int64 type and checked for NaN values after coerce being used.There was one missing value found in "WInd" which in the original dataframe was corresponds to  "? Not available" and therefore can't be turned into an integer.

df=df.rename(columns={"Wind": "wind", "Weather Conditions": "conditions", "Country" : "country", "City": "city", "Temperature": "temp_f", "Time": "time", "Link": "link"})

print(df.columns.tolist())

df["temp_c"]=((df["temp_f"]-32)*5/9).round(1)
print (df["temp_c"].head(5))

##for the future convenience of SQL I decided to rename columns with all lower characters. I also added a column with temperature in Celcius. 


conn= sqlite3.connect("weather_scraping.db")
df.to_sql("weather", conn, if_exists="replace", index=False)
result = pd.read_sql_query("SELECT * FROM weather", conn)
print(result)

conn.close()

##Created a SQL database with cleaned data