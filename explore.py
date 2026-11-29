#1. What does a boolean filter do?
# A boolean filter checks each row against a condition
# and only keeps the rows where the condition is true.

# 2. What is the difference between df["revenue"] and
# df[["revenue"]]?
# The first returns a Series, while the second returns
# a DataFrame with one column. This matters when a
# function requires a specific data structure.

# 3. Why would you choose pandas over Excel?
# Pandas allows you to automate data analysis and reuse
# code instead of manually repeating the same steps.

#Exercise 1 - Load it
import pandas as pd

# Exercise 1 - Load it
df = pd.read_csv('data/retail_sales.csv')

print("Exercise 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)
#Exercise 2 - filter by region
print("\nExercise 2")
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

#Exercise 3 - Top 5 by revenue
# Exercise 3 - Top 5 by revenue
print("\nExercise 3")

top5 = df.sort_values('revenue', ascending=False).head(5)

print(top5)

#Exercise 4 - Two condition filter
print("\nExercise 4")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

#Exercise 5 - A new column
print("\Exercise 5")
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# Exercise 6 - Unique values
print("\nExercise 6")

print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7 - Select columns
print("\nExercise 7")

subset = df[['region', 'product', 'revenue']]

print(subset.shape)

# Exercise 8 - Save
print("\nExercise 8")

df.to_csv('data/explored.csv', index=False)

print("File saved successfully.")