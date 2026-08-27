"""
Week 3 Task - Advanced Data Analysis and Visualization in Logistics
Step 1: Data Simulation

Simulates a hypothetical logistics dataset with 1,000 shipment records.
"""

import numpy as np
import pandas as pd

np.random.seed(42)

N = 1000

regions = ["North", "South", "East", "West", "Central"]
modes = ["Road", "Rail", "Air", "Sea"]

# Base distance per mode (km) - air/sea used for longer hauls typically
distance_km = np.random.gamma(shape=2.2, scale=180, size=N).round(1)
distance_km = np.clip(distance_km, 15, 3000)

mode = np.random.choice(modes, size=N, p=[0.55, 0.20, 0.10, 0.15])
region = np.random.choice(regions, size=N)

# Shipment volume (in kg)
shipment_volume_kg = np.random.gamma(shape=3.0, scale=250, size=N).round(0)
shipment_volume_kg = np.clip(shipment_volume_kg, 20, 5000)

# Base delivery time depends on distance and mode, with noise and occasional delay spikes
mode_speed_factor = {"Road": 55, "Rail": 65, "Air": 700, "Sea": 28}  # km/day equivalent
base_days = np.array([distance_km[i] / mode_speed_factor[mode[i]] for i in range(N)])
handling_days = np.random.normal(1.2, 0.4, N).clip(0.2, None)
delay_spike = np.random.choice([0, 1], size=N, p=[0.88, 0.12]) * np.random.exponential(2.5, N)
noise = np.random.normal(0, 0.5, N)

delivery_time_days = (base_days + handling_days + delay_spike + noise).clip(0.5, None).round(1)

# Transportation cost depends on distance, volume, mode cost factor, plus noise
mode_cost_factor = {"Road": 0.9, "Rail": 0.6, "Air": 3.2, "Sea": 0.35}
base_cost = np.array([
    distance_km[i] * mode_cost_factor[mode[i]] * (0.4 + shipment_volume_kg[i] / 1000)
    for i in range(N)
])
cost_noise = np.random.normal(1, 0.08, N)
transportation_cost = (base_cost * cost_noise).round(2)

# Fuel surcharge (correlated with distance)
fuel_surcharge = (distance_km * np.random.uniform(0.03, 0.07, N)).round(2)

# On-time flag: late if delivery_time_days exceeds a mode-specific SLA
sla_days = {"Road": 5, "Rail": 6, "Air": 2, "Sea": 12}
on_time = np.array([
    "On-Time" if delivery_time_days[i] <= sla_days[mode[i]] else "Delayed"
    for i in range(N)
])

# Simulate a date range across one year for trend analysis
dates = pd.date_range("2025-01-01", periods=365, freq="D")
shipment_date = np.random.choice(dates, size=N)

df = pd.DataFrame({
    "shipment_id": [f"SHP-{i+1:05d}" for i in range(N)],
    "shipment_date": shipment_date,
    "region": region,
    "transport_mode": mode,
    "distance_km": distance_km,
    "shipment_volume_kg": shipment_volume_kg,
    "delivery_time_days": delivery_time_days,
    "transportation_cost_usd": transportation_cost,
    "fuel_surcharge_usd": fuel_surcharge,
    "delivery_status": on_time,
})

df = df.sort_values("shipment_date").reset_index(drop=True)
df.to_csv("outputs/logistics_dataset.csv", index=False)

print(df.head(10).to_string())
print("\nShape:", df.shape)
print("\nDtypes:\n", df.dtypes)
