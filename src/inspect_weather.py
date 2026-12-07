
import pandas as pd

# Load weather data, skipping the metadata row
df = pd.read_csv("data/raw/weather.csv", skiprows=2)

print("\n--- First 5 Records ---")
print(df.head())

print("\n--- Shape ---")
print(df.shape)

print("\n--- Columns ---")
print(df.columns)

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Missing Values ---")
print(df.isnull().sum())
