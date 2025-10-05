#Part 1: Loading and Exploring data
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

#Basic Data Analysis
#Basic statistics of the money column
basic_statistics=df.describe()
print(basic_statistics)

#average price for the different coffee types sold
avg_coffee_price_per_type=df.groupby('coffee_name')['money'].mean()
print(avg_coffee_price_per_type)

#Findings so far
#1. The cheapest item is Espresso and the most expensive is Hot Chocolate
#2.The lowest sale is 18.12 and the highest is 40.00
#The average price of coffee sold is 31.75










