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



