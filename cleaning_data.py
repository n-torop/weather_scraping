import pandas as pd

mf=pd.read_csv("weather_data.csv")
df=mf.copy()
print ("First rows: ")
print (df.head(5))
print ("Dimensions: ")
print (df.shape)
print ("Types: ")
print (df.dtypes)
print ("Number of zeros: ")
print (df.isna().sum())
print ("Duplicates ")
print (df.duplicated().sum())

print ("conditions: ")
print (df["Weather Conditions"])