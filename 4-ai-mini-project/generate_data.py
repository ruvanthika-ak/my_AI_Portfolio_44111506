
import pandas as pd
import random
from datetime import date, timedelta

# Cities included in our dataset
cities = [
    "Chennai",
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Kolkata",
    "Pune"
]

records = []

# Generate 30 days of sample data
start_date = date(2026, 1, 1)

for day in range(30):
    current_date = start_date + timedelta(days=day)

    for city in cities:
        pm25 = random.randint(10, 200)
        pm10 = random.randint(20, 300)
        no2 = random.randint(5, 100)

        # Generate a sample AQI value
        aqi = random.randint(0, 500)

        records.append({
            "date": current_date,
            "city": city,
            "pm25": pm25,
            "pm10": pm10,
            "no2": no2,
            "aqi": aqi
        })

# Convert records into a Pandas DataFrame
df = pd.DataFrame(records)

# Save the dataset inside the data folder
df.to_csv("data/air_quality.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
