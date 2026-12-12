import pandas as pd

data = pd.read_csv("Unemployment in India.csv")

print("Dataset loaded successfully!")
print(data.head())
print("Dataset Shape:")
print(data.shape)

print("Column Names:")
print(data.columns.tolist())

print("Dataset Information:")
data.info()
print("Missing Values:")
print(data.isnull().sum())
data = data.dropna()

print("After cleaning:")
print(data.shape)

print("Remaining missing values:")
print(data.isnull().sum())
data.columns = data.columns.str.strip()

print("Cleaned Column Names:")
print(data.columns.tolist())
data['Date'] = pd.to_datetime(data['Date'].str.strip(), dayfirst=True)

print(data['Date'].dtype)
print(data['Date'].head())
print("Statistical Summary:")
print(data.describe())
unemployment = 'Estimated Unemployment Rate (%)'

print("Average Unemployment Rate:")
print(data[unemployment].mean())

print("Highest Unemployment Rate:")
print(data[unemployment].max())

print("Lowest Unemployment Rate:")
print(data[unemployment].min())
region_unemployment = data.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

print("Average Unemployment Rate by Region:")
print(region_unemployment.sort_values(ascending=False))
import matplotlib.pyplot as plt

region_unemployment = data.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

region_unemployment = region_unemployment.sort_values(ascending=False)

plt.figure(figsize=(12, 6))
region_unemployment.plot(kind='bar')

plt.title('Average Unemployment Rate by Region')
plt.xlabel('Region')
plt.ylabel('Unemployment Rate (%)')

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
monthly_unemployment = data.groupby('Date')['Estimated Unemployment Rate (%)'].mean()

plt.figure(figsize=(10, 5))

monthly_unemployment.plot(kind='line', marker='o')

plt.title('Unemployment Rate Over Time in India')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')

plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.show()
area_unemployment = data.groupby('Area')['Estimated Unemployment Rate (%)'].mean()

print("Average Unemployment Rate by Area:")
print(area_unemployment)

plt.figure(figsize=(7, 5))

area_unemployment.plot(kind='bar')

plt.title('Rural vs Urban Unemployment Rate')
plt.xlabel('Area')
plt.ylabel('Unemployment Rate (%)')

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
before_covid = data[data['Date'] < '2020-03-01']

during_covid = data[data['Date'] >= '2020-03-01']

print("Before COVID Average Unemployment:")
print(before_covid['Estimated Unemployment Rate (%)'].mean())

print("During COVID Average Unemployment:")
print(during_covid['Estimated Unemployment Rate (%)'].mean())
covid_data = pd.Series({
    'Before COVID': before_covid['Estimated Unemployment Rate (%)'].mean(),
    'During COVID': during_covid['Estimated Unemployment Rate (%)'].mean()
})

plt.figure(figsize=(7, 5))

covid_data.plot(kind='bar')

plt.title('Unemployment Before and During COVID-19')
plt.xlabel('Period')
plt.ylabel('Average Unemployment Rate (%)')

plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
data.to_csv("Cleaned_Unemployment_Data.csv", index=False)

print("Cleaned dataset saved successfully!")
print("\nPROJECT CONCLUSION")
print("1. Average unemployment rate is 11.79%.")
print("2. Urban unemployment is higher than rural unemployment.")
print("3. Unemployment increased during the COVID period.")
print("4. Tripura has the highest average unemployment rate in this dataset.")
print("5. The dataset shows unemployment trends across Indian regions.")
