import pandas as pd

# Load the dataset
df = pd.read_csv("data/uber.csv")

# Drop columns we don't need
df = df.drop(columns=["Unnamed: 0", "key"])

# Drop rows with missing values (only ~1 row has gaps)
df = df.dropna()

print("Shape after cleaning:", df.shape)
print(df.head())

# Convert pickup_datetime from text to an actual datetime object
df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"])

# Extract useful parts
df["hour"] = df["pickup_datetime"].dt.hour
df["day"] = df["pickup_datetime"].dt.day
df["month"] = df["pickup_datetime"].dt.month
df["year"] = df["pickup_datetime"].dt.year
df["day_of_week"] = df["pickup_datetime"].dt.day_name()

print(df[["pickup_datetime", "hour", "day", "month", "year", "day_of_week"]].head())

import numpy as np

def haversine_distance(lat1, lon1, lat2, lon2):
    # Radius of Earth in km
    R = 6371

    # Convert degrees to radians
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    c = 2 * np.arcsin(np.sqrt(a))

    return R * c

df["distance_km"] = haversine_distance(
    df["pickup_latitude"], df["pickup_longitude"],
    df["dropoff_latitude"], df["dropoff_longitude"]
)

print(df[["distance_km", "fare_amount"]].describe())

# Keep only realistic values
df = df[(df["fare_amount"] > 0) & (df["fare_amount"] < 200)]
df = df[(df["distance_km"] > 0) & (df["distance_km"] < 100)]
df = df[(df["passenger_count"] > 0) & (df["passenger_count"] <= 6)]

print("Shape after removing bad data:", df.shape)
print(df[["distance_km", "fare_amount"]].describe())

import pandas as pd
import numpy as np

def haversine_distance(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat/2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon/2)**2
    c = 2 * np.arcsin(np.sqrt(a))
    return R * c

def load_and_clean_data(filepath="data/uber.csv"):
    df = pd.read_csv(filepath)

    df = df.drop(columns=["Unnamed: 0", "key"])
    df = df.dropna()

    df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"])
    df["hour"] = df["pickup_datetime"].dt.hour
    df["day"] = df["pickup_datetime"].dt.day
    df["month"] = df["pickup_datetime"].dt.month
    df["year"] = df["pickup_datetime"].dt.year
    df["day_of_week"] = df["pickup_datetime"].dt.day_name()

    df["distance_km"] = haversine_distance(
        df["pickup_latitude"], df["pickup_longitude"],
        df["dropoff_latitude"], df["dropoff_longitude"]
    )

    df = df[(df["fare_amount"] > 0) & (df["fare_amount"] < 200)]
    df = df[(df["distance_km"] > 0) & (df["distance_km"] < 100)]
    df = df[(df["passenger_count"] > 0) & (df["passenger_count"] <= 6)]

    return df

if __name__ == "__main__":
    df = load_and_clean_data()
    print("Final cleaned shape:", df.shape)
    df.to_csv("data/uber_cleaned.csv", index=False)
    print("Saved cleaned data to data/uber_cleaned.csv")