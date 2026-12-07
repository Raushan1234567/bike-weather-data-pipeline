import pandas as pd

# Load processed dataset
df = pd.read_csv("data/processed/daily_bike_weather.csv")

# =====================================
# STEP 1: BASIC STATISTICS
# =====================================

print("--- BASIC STATISTICS ---")

print(df.describe())

# =====================================
# STEP 2: HIGHEST AND LOWEST RIDES
# =====================================

print("\n--- HIGHEST BIKE RIDES ---")

highest = df.loc[df["total_rides"].idxmax()]

print(highest)

print("\n--- LOWEST BIKE RIDES ---")

lowest = df.loc[df["total_rides"].idxmin()]

print(lowest)

# =====================================
# STEP 3: AVERAGE RIDES
# =====================================

average_rides = df["total_rides"].mean()
# =====================================
# STEP 4: CORRELATION ANALYSIS
# =====================================

print("\n--- WEATHER AND BIKE RIDE CORRELATION ---")

correlation = df[
    [
        "total_rides",
        "temperature_2m_mean (°C)",
        "precipitation_sum (mm)"
    ]
].corr()
print("\nAverage daily rides:", average_rides)
print(correlation)

# Relationship with bike rides
print("\nCorrelation with Bike Rides:")

print(
    "Temperature:",
    correlation.loc[
        "total_rides",
        "temperature_2m_mean (°C)"
    ]
)

print(
    "Rainfall:",
    correlation.loc[
        "total_rides",
        "precipitation_sum (mm)"
    ]
)
