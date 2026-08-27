"""
Week 3 Task - Advanced Data Analysis and Visualization in Logistics
Step 2: Exploratory Data Analysis (EDA)
"""

import pandas as pd

pd.set_option("display.width", 120)

df = pd.read_csv("outputs/logistics_dataset.csv", parse_dates=["shipment_date"])

print("=" * 70)
print("CENTRAL TENDENCY & DISPERSION - Numeric Variables")
print("=" * 70)
numeric_cols = ["distance_km", "shipment_volume_kg", "delivery_time_days",
                "transportation_cost_usd", "fuel_surcharge_usd"]
desc = df[numeric_cols].describe().T
desc["skew"] = df[numeric_cols].skew()
print(desc.round(2))

print("\n" + "=" * 70)
print("DELIVERY STATUS BREAKDOWN")
print("=" * 70)
print(df["delivery_status"].value_counts())
print(df["delivery_status"].value_counts(normalize=True).mul(100).round(1).astype(str) + "%")

print("\n" + "=" * 70)
print("DELAY RATE BY TRANSPORT MODE")
print("=" * 70)
delay_by_mode = (
    df.groupby("transport_mode")["delivery_status"]
    .apply(lambda s: (s == "Delayed").mean() * 100)
    .round(1)
    .sort_values(ascending=False)
)
print(delay_by_mode)

print("\n" + "=" * 70)
print("AVERAGE COST & DELIVERY TIME BY TRANSPORT MODE")
print("=" * 70)
mode_summary = df.groupby("transport_mode").agg(
    avg_cost=("transportation_cost_usd", "mean"),
    avg_delivery_days=("delivery_time_days", "mean"),
    avg_distance=("distance_km", "mean"),
    shipment_count=("shipment_id", "count"),
).round(2)
print(mode_summary)

print("\n" + "=" * 70)
print("AVERAGE COST BY REGION")
print("=" * 70)
region_summary = df.groupby("region").agg(
    avg_cost=("transportation_cost_usd", "mean"),
    total_volume_kg=("shipment_volume_kg", "sum"),
    shipment_count=("shipment_id", "count"),
).round(2)
print(region_summary)

print("\n" + "=" * 70)
print("CORRELATION MATRIX (numeric variables)")
print("=" * 70)
corr = df[numeric_cols].corr().round(2)
print(corr)

print("\n" + "=" * 70)
print("MONTHLY TREND (avg cost & delivery time)")
print("=" * 70)
df["month"] = df["shipment_date"].dt.to_period("M")
monthly = df.groupby("month").agg(
    avg_cost=("transportation_cost_usd", "mean"),
    avg_delivery_days=("delivery_time_days", "mean"),
    shipment_count=("shipment_id", "count"),
).round(2)
print(monthly)
