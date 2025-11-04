#Part 1: Loading and Exploring data
#import pandas library
import pandas as pd

#import matplotlib
import matplotlib.pyplot as plt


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

#Task 3:Visualizing data
#Line chart of coffee_name vs price

#group sales by the date and get the average price for each
daily_avg=df.groupby('date')['money'].mean().reset_index()
plt.plot(daily_avg['date'], daily_avg['money'],marker='o')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.title('Average Sales Over Time')
#plt.show()-> plt.savefig() has been used since there's no GUI for the plot to be displayed
plt.savefig('coffee_plot.png')


#Bar chart showing average price per coffee type
print(df.columns)
avg_coffee_price_per_type=avg_coffee_price_per_type.reset_index().plot(kind='bar')
plt.xlabel('Coffee Type')
plt.xticks(rotation=45,ha='right')
plt.ylabel('Average Price')
plt.title('Average Coffee Prices')
#plt.show()-> plt.savefig() has been used since there's no GUI for the plot to be displayed
plt.savefig('coffee_price.png')

#A histogram showing the distribution of the average prices of coffee sold
df['money'].plot(kind='hist',bins=10,edgecolor='black')
plt.xlabel('Price')
plt.ylabel('Coffee Prices')
plt.ylim(0,45)
plt.title('Coffee Price Distribution')
#plt.show()-> plt.savefig() has been used since there's no GUI for the plot to be displayed
plt.savefig('coffee_histogram.png')

#Scatter plot
df.plot(kind='scatter' , x='coffee_name',y='money',color='red')
plt.xlabel('Coffee Type')
plt.xticks(rotation=45,ha='right')
plt.ylabel('Price')     
plt.title('Coffee Price Scatter Plot')
#plt.show()-> plt.savefig() has been used since there's no GUI for the plot to be displayed
plt.savefig('coffee_scatter.png')










