
import pandas as pd

# =====================================
# STEP 1: LOAD BOTH DATASETS
# =====================================

bike_df = pd.read_csv("data/raw/bike_trips.csv")

weather_df = pd.read_csv(
    "data/raw/weather.csv",
    skiprows=2
)

print("Bike records:", len(bike_df))
print("Weather records:", len(weather_df))


# =====================================
# STEP 2: CONVERT DATE COLUMNS
# =====================================

bike_df["Start Time"] = pd.to_datetime(bike_df["Start Time"])

bike_df["date"] = bike_df["Start Time"].dt.date

weather_df["time"] = pd.to_datetime(weather_df["time"])

weather_df["date"] = weather_df["time"].dt.date


# =====================================
# STEP 3: COUNT BIKE RIDES PER DAY
# =====================================

daily_rides = (
    bike_df.groupby("date")
    .size()
    .reset_index(name="total_rides")
)

print("\n--- Daily Bike Rides ---")
print(daily_rides.head())


# =====================================
# STEP 4: SELECT WEATHER COLUMNS
# =====================================

weather_clean = weather_df[
    [
        "date",
        "temperature_2m_mean (°C)",
        "precipitation_sum (mm)",
        "weather_code (wmo code)"
    ]
]


# =====================================
# STEP 5: JOIN BOTH DATASETS
# =====================================

combined_df = pd.merge(
    daily_rides,
    weather_clean,
    on="date",
    how="inner"
)

print("\n--- Combined Dataset ---")
print(combined_df.head())

print("\nCombined shape:", combined_df.shape)


# =====================================
# STEP 6: SAVE COMBINED DATASET
# =====================================

combined_df.to_csv(
    "data/processed/daily_bike_weather.csv",
    index=False
)

print("\nCombined dataset saved successfully!")

print("\n--- Final Dataset Information ---")
print(combined_df.info())

print("\n--- Missing Values ---")
print(combined_df.isnull().sum())
