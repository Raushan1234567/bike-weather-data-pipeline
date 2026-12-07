
import pandas as pd
import matplotlib.pyplot as plt

# Load processed dataset
df = pd.read_csv("data/processed/daily_bike_weather.csv")

# Create one figure with two charts side by side
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# =====================================
# CHART 1: TEMPERATURE VS BIKE RIDES
# =====================================

axes[0].scatter(
    df["temperature_2m_mean (°C)"],
    df["total_rides"]
)

axes[0].set_xlabel("Average Temperature (°C)")
axes[0].set_ylabel("Total Bike Rides")
axes[0].set_title("Temperature vs Bike Rides")
axes[0].grid(True)

# =====================================
# CHART 2: RAINFALL VS BIKE RIDES
# =====================================

axes[1].scatter(
    df["precipitation_sum (mm)"],
    df["total_rides"]
)

axes[1].set_xlabel("Daily Rainfall (mm)")
axes[1].set_ylabel("Total Bike Rides")
axes[1].set_title("Rainfall vs Bike Rides")
axes[1].grid(True)

# Adjust spacing
plt.tight_layout()

# Save both charts together
plt.savefig("data/processed/weather_analysis.png")

# Display both charts
plt.show()
