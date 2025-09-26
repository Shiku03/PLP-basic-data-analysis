#import pandas library
import pandas as pd

#load the coffee sales data
df= pd.read_csv('coffee_sales.csv')

#print the first few rows of the loaded data
print(df.head())

#get information about the data
df.info()
#check the data types of the loaded data
print(df.dtypes)

#check for any missing values
print(df.isnull().any().any())
#result is true, so missing values exist
#calculate the percentage of missing values 
total_missing_values=df.isnull().sum().sum()
missing_percentage=total_missing_values*100/df.size
print(missing_percentage)

#data cleaning by dropping rows with missing valuea
#drop rows with any missing value
dropped_rows=df.dropna()
print(dropped_rows)




