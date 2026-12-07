
import pandas as pd

# =====================================
# STEP 1: LOAD PROCESSED DATA
# =====================================

df = pd.read_csv("data/processed/daily_bike_weather.csv")

print("--- DATA QUALITY VALIDATION ---")

# =====================================
# STEP 2: CHECK MISSING VALUES
# =====================================

print("\n1. Checking Missing Values")

missing_values = df.isnull().sum()

print(missing_values)

if missing_values.sum() == 0:
    print("PASS: No missing values found")
else:
    print("FAIL: Missing values found")


# =====================================
# STEP 3: CHECK DUPLICATE DATES
# =====================================

print("\n2. Checking Duplicate Dates")

duplicate_dates = df["date"].duplicated().sum()

print("Duplicate dates:", duplicate_dates)

if duplicate_dates == 0:
    print("PASS: No duplicate dates")
else:
    print("FAIL: Duplicate dates found")


# =====================================
# STEP 4: CHECK NEGATIVE BIKE RIDES
# =====================================

print("\n3. Checking Negative Bike Rides")

negative_rides = (df["total_rides"] < 0).sum()

print("Negative ride records:", negative_rides)

if negative_rides == 0:
    print("PASS: No negative ride counts")
else:
    print("FAIL: Negative ride counts found")


# =====================================
# STEP 5: CHECK TEMPERATURE
# =====================================

print("\n4. Checking Temperature")

invalid_temperature = (
    (df["temperature_2m_mean (°C)"] < -50) |
    (df["temperature_2m_mean (°C)"] > 60)
).sum()

print("Invalid temperature records:", invalid_temperature)

if invalid_temperature == 0:
    print("PASS: Temperature values are within the chosen limits")
else:
    print("FAIL: Invalid temperature values found")


# =====================================
# STEP 6: CHECK NEGATIVE RAINFALL
# =====================================

print("\n5. Checking Rainfall")

negative_rainfall = (
    df["precipitation_sum (mm)"] < 0
).sum()

print("Negative rainfall records:", negative_rainfall)

if negative_rainfall == 0:
    print("PASS: No negative rainfall values")
else:
    print("FAIL: Negative rainfall values found")


# =====================================
# STEP 7: CHECK DATE COVERAGE
# =====================================

print("\n6. Checking Date Coverage")

df["date"] = pd.to_datetime(df["date"])

expected_dates = pd.date_range(
    start="2015-10-01",
    end="2015-10-31"
)

actual_dates = pd.DatetimeIndex(df["date"])

missing_dates = expected_dates.difference(actual_dates)

unexpected_dates = actual_dates.difference(expected_dates)

print("Expected dates:", len(expected_dates))
print("Actual dates:", len(actual_dates))
print("Missing dates:", list(missing_dates))
print("Unexpected dates:", list(unexpected_dates))

if len(missing_dates) == 0 and len(unexpected_dates) == 0:
    print("PASS: All October dates are present")
else:
    print("FAIL: Date coverage problem found")


# =====================================
# FINAL RESULT
# =====================================

print("\n--- VALIDATION COMPLETED ---")
