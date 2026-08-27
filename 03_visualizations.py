"""
Week 3 Task - Advanced Data Analysis and Visualization in Logistics
Step 3: Visualizations
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["font.size"] = 10

OUT = "outputs"

df = pd.read_csv("outputs/logistics_dataset.csv", parse_dates=["shipment_date"])
df["month"] = df["shipment_date"].dt.to_period("M").astype(str)

# ---------------------------------------------------------------
# 1. Histogram - Delivery Time Distribution
# ---------------------------------------------------------------
plt.figure(figsize=(7, 4.5))
sns.histplot(df["delivery_time_days"], bins=30, kde=True, color="#4C72B0")
plt.title("Distribution of Delivery Times")
plt.xlabel("Delivery Time (days)")
plt.ylabel("Number of Shipments")
plt.tight_layout()
plt.savefig(f"{OUT}/chart1_delivery_time_hist.png")
plt.close()

# ---------------------------------------------------------------
# 2. Boxplot - Delivery Time by Transport Mode
# ---------------------------------------------------------------
plt.figure(figsize=(7, 4.5))
order = df.groupby("transport_mode")["delivery_time_days"].median().sort_values().index
sns.boxplot(data=df, x="transport_mode", y="delivery_time_days", order=order)
plt.title("Delivery Time by Transport Mode")
plt.xlabel("Transport Mode")
plt.ylabel("Delivery Time (days)")
plt.tight_layout()
plt.savefig(f"{OUT}/chart2_delivery_by_mode_box.png")
plt.close()

# ---------------------------------------------------------------
# 3. Scatter - Transportation Cost vs Distance (colored by mode)
# ---------------------------------------------------------------
plt.figure(figsize=(7, 4.5))
sns.scatterplot(
    data=df, x="distance_km", y="transportation_cost_usd",
    hue="transport_mode", alpha=0.6, s=35
)
plt.title("Transportation Cost vs. Distance")
plt.xlabel("Distance (km)")
plt.ylabel("Transportation Cost (USD)")
plt.legend(title="Mode", loc="upper left")
plt.tight_layout()
plt.savefig(f"{OUT}/chart3_cost_vs_distance_scatter.png")
plt.close()

# ---------------------------------------------------------------
# 4. Correlation Heatmap
# ---------------------------------------------------------------
numeric_cols = ["distance_km", "shipment_volume_kg", "delivery_time_days",
                "transportation_cost_usd", "fuel_surcharge_usd"]
plt.figure(figsize=(6.5, 5.2))
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1,
            square=True, linewidths=0.5)
plt.title("Correlation Matrix of Key Logistics Variables")
plt.tight_layout()
plt.savefig(f"{OUT}/chart4_correlation_heatmap.png")
plt.close()

# ---------------------------------------------------------------
# 5. Bar Chart - Average Cost & Delay Rate by Mode
# ---------------------------------------------------------------
mode_summary = df.groupby("transport_mode").agg(
    avg_cost=("transportation_cost_usd", "mean"),
    delay_rate=("delivery_status", lambda s: (s == "Delayed").mean() * 100),
).sort_values("avg_cost", ascending=False)

fig, ax1 = plt.subplots(figsize=(7.2, 4.5))
bars = ax1.bar(mode_summary.index, mode_summary["avg_cost"], color="#55A868", alpha=0.85)
ax1.set_ylabel("Average Transportation Cost (USD)", color="#2c6b3f")
ax1.set_xlabel("Transport Mode")
ax1.tick_params(axis="y", labelcolor="#2c6b3f")

ax2 = ax1.twinx()
ax2.plot(mode_summary.index, mode_summary["delay_rate"], color="#C44E52",
         marker="o", linewidth=2.5, markersize=7)
ax2.set_ylabel("Delay Rate (%)", color="#C44E52")
ax2.tick_params(axis="y", labelcolor="#C44E52")
ax2.set_ylim(0, 100)

plt.title("Average Cost vs. Delay Rate by Transport Mode")
fig.tight_layout()
plt.savefig(f"{OUT}/chart5_cost_delay_by_mode.png")
plt.close()

# ---------------------------------------------------------------
# 6. Line Chart - Monthly Trend of Avg Cost and Delivery Time
# ---------------------------------------------------------------
monthly = df.groupby("month").agg(
    avg_cost=("transportation_cost_usd", "mean"),
    avg_delivery_days=("delivery_time_days", "mean"),
).reset_index()

fig, ax1 = plt.subplots(figsize=(8, 4.5))
ax1.plot(monthly["month"], monthly["avg_cost"], color="#4C72B0", marker="o", label="Avg Cost (USD)")
ax1.set_ylabel("Average Cost (USD)", color="#4C72B0")
ax1.tick_params(axis="y", labelcolor="#4C72B0")
ax1.tick_params(axis="x", rotation=45)

ax2 = ax1.twinx()
ax2.plot(monthly["month"], monthly["avg_delivery_days"], color="#DD8452", marker="s",
         label="Avg Delivery Time (days)")
ax2.set_ylabel("Average Delivery Time (days)", color="#DD8452")
ax2.tick_params(axis="y", labelcolor="#DD8452")

plt.title("Monthly Trend: Average Cost & Delivery Time (2025)")
fig.tight_layout()
plt.savefig(f"{OUT}/chart6_monthly_trend.png")
plt.close()

# ---------------------------------------------------------------
# 7. Stacked Bar - Delivery Status Share by Region
# ---------------------------------------------------------------
status_region = pd.crosstab(df["region"], df["delivery_status"], normalize="index") * 100
status_region = status_region[["On-Time", "Delayed"]]

plt.figure(figsize=(7, 4.5))
status_region.plot(kind="bar", stacked=True, color=["#55A868", "#C44E52"], ax=plt.gca())
plt.title("On-Time vs. Delayed Shipment Share by Region")
plt.xlabel("Region")
plt.ylabel("Share of Shipments (%)")
plt.xticks(rotation=0)
plt.legend(title="Status")
plt.tight_layout()
plt.savefig(f"{OUT}/chart7_status_by_region.png")
plt.close()

print("All charts generated successfully.")
import os
for f in sorted(os.listdir(OUT)):
    if f.endswith(".png"):
        print(f, os.path.getsize(f"{OUT}/{f}"), "bytes")
