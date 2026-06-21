import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

fake = Faker()
np.random.seed(42)
random.seed(42)

# Create output folder
os.makedirs("smartcommute_data", exist_ok=True)

# ─────────────────────────────────────────
# TABLE 1: ROUTES
# ─────────────────────────────────────────
route_names = [
    "City Center - Airport",
    "North Hub - South Mall",
    "East Park - West Station",
    "University - Tech Park",
    "Old Town - New Market",
    "Harbor - Hill Top",
    "Stadium - Central Park",
    "Hospital - Railway Station",
    "School Zone - Industrial Area",
    "Lake View - Downtown"
]

routes = pd.DataFrame({
    "route_id":    [f"R{str(i+1).zfill(3)}" for i in range(10)],
    "route_name":  route_names,
    "zone":        ["A","A","B","B","C","C","A","B","C","A"],
    "distance_km": np.round(np.random.uniform(5, 35, 10), 1),
    "num_stops":   np.random.randint(5, 20, 10)
})

# ─────────────────────────────────────────
# TABLE 2: DRIVERS
# ─────────────────────────────────────────
drivers = pd.DataFrame({
    "driver_id":        [f"D{str(i+1).zfill(3)}" for i in range(30)],
    "driver_name":      [fake.name() for _ in range(30)],
    "experience_years": np.random.randint(1, 20, 30),
    "shift":            np.random.choice(["Morning", "Afternoon", "Night"], 30)
})

# ─────────────────────────────────────────
# TABLE 3: TRIPS (main fact table)
# ─────────────────────────────────────────
hours = list(range(5, 23))   # hours 5 to 22
weights = np.array([1,2,4,5,6,5,3,3,4,5,6,5,4,3,3,4,5,4], dtype=float)
weights = weights / weights.sum()

trips = []
start_date = datetime(2024, 1, 1)

for i in range(2000):
    trip_date = start_date + timedelta(days=random.randint(0, 364))
    route     = random.choice(routes["route_id"].tolist())
    hour      = np.random.choice(hours, p=weights)
    scheduled_time = trip_date.replace(hour=int(hour), minute=random.randint(0, 59))

    is_peak = hour in [8, 9, 17, 18, 19]
    is_rainy = random.random() < 0.2

    # Delay logic: peak hours and rain increase delay
    base_delay = np.random.exponential(5)
    if is_peak:  base_delay += np.random.uniform(5, 20)
    if is_rainy: base_delay += np.random.uniform(3, 10)
    delay_minutes = round(min(base_delay, 60), 1)

    # Passenger logic: peak hours have more passengers
    base_passengers = np.random.randint(10, 60)
    if is_peak: base_passengers += np.random.randint(20, 50)
    passengers = min(base_passengers, 120)

    trips.append({
        "trip_id":           f"T{str(i+1).zfill(5)}",
        "route_id":          route,
        "driver_id":         random.choice(drivers["driver_id"].tolist()),
        "trip_date":         trip_date.date(),
        "scheduled_time":    scheduled_time.strftime("%H:%M"),
        "delay_minutes":     delay_minutes,
        "passenger_count":   passengers,
        "is_peak_hour":      is_peak,
        "weather":           "Rainy" if is_rainy else random.choice(["Sunny","Cloudy","Windy"]),
        "fare_collected_inr": round(passengers * np.random.uniform(10, 25), 2),
        "on_time":           delay_minutes <= 5
    })

trips_df = pd.DataFrame(trips)

# ─────────────────────────────────────────
# TABLE 4: PASSENGER FEEDBACK
# ─────────────────────────────────────────
feedback = pd.DataFrame({
    "feedback_id":        [f"F{str(i+1).zfill(4)}" for i in range(500)],
    "trip_id":            np.random.choice(trips_df["trip_id"], 500, replace=False),
    "rating":             np.random.choice([1,2,3,4,5], 500, p=[0.05,0.1,0.2,0.35,0.3]),
    "complaint_category": np.random.choice(
        ["Delay","Overcrowding","Cleanliness","Driver Behavior","None"],
        500, p=[0.25,0.2,0.15,0.1,0.3]
    )
})

# ─────────────────────────────────────────
# SAVE ALL FILES
# ─────────────────────────────────────────
routes.to_csv("smartcommute_data/routes.csv", index=False)
drivers.to_csv("smartcommute_data/drivers.csv", index=False)
trips_df.to_csv("smartcommute_data/trips.csv", index=False)
feedback.to_csv("smartcommute_data/feedback.csv", index=False)

print("✅ All 4 CSV files created successfully!")
print(f"\n📁 Files saved in: smartcommute_data/")
print(f"   → routes.csv     : {len(routes)} rows")
print(f"   → drivers.csv    : {len(drivers)} rows")
print(f"   → trips.csv      : {len(trips_df)} rows")
print(f"   → feedback.csv   : {len(feedback)} rows")
print("\n🎉 You're ready for Day 1! Open the smartcommute_data folder to see your files.")