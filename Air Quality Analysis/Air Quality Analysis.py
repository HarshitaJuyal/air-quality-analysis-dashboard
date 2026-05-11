import pandas as pd

# Load dataset
df = pd.read_csv("city_day.csv")

# Show first 5 rows
print(df.head())

# Show dataset information
print(df.info())

# Show missing values
print(df.isnull().sum())

# Remove rows where AQI is missing
df = df.dropna(subset=['AQI'])

# Fill remaining missing numeric values with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Check missing values again
print(df.isnull().sum())

import matplotlib.pyplot as plt

# Average AQI by City
city_aqi = df.groupby('City')['AQI'].mean().sort_values(ascending=False).head(10)

# Create bar chart
city_aqi.plot(kind='bar')

# Chart title
plt.title("Top 10 Most Polluted Cities")

# X-axis label
plt.xlabel("City")

# Y-axis label
plt.ylabel("Average AQI")

# Show graph
plt.show()

# Convert Date column into datetime format
df['Date'] = pd.to_datetime(df['Date'])

# Create Year column
df['Year'] = df['Date'].dt.year

# Average AQI year-wise
yearly_aqi = df.groupby('Year')['AQI'].mean()

# Create line graph
plt.figure(figsize=(10,5))

plt.plot(yearly_aqi.index, yearly_aqi.values, marker='o')

# Title
plt.title("Year-wise Average AQI Trend")

# X-axis label
plt.xlabel("Year")

# Y-axis label
plt.ylabel("Average AQI")

# Show grid
plt.grid(True)

# Show graph
plt.show()

plt.close('all')
# Count AQI categories
aqi_bucket_counts = df['AQI_Bucket'].value_counts()

# Create pie chart
plt.figure(figsize=(8,8))

plt.pie(
    aqi_bucket_counts,
    labels=aqi_bucket_counts.index,
    autopct='%1.1f%%'
)

# Title
plt.title("AQI Category Distribution")

# Show chart
plt.show()

# Export cleaned dataset
df.to_csv("cleaned_air_quality_data.csv", index=False)

print("Cleaned dataset exported successfully!")