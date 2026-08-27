# Advanced Data Analysis and Visualization in Logistics

Exploratory data analysis (EDA) and visualization project built on a simulated logistics
dataset, covering delivery times, shipment volumes, transportation costs, and delivery
reliability across transport modes and regions. Built with Python (pandas, NumPy,
matplotlib, seaborn) as part of a Week 3 data analysis task.

## What this project does

1. **Simulates a realistic logistics dataset** (1,000 shipment records) with dependent
   relationships between distance, transport mode, delivery time, and cost — rather than
   pure random noise — so the resulting analysis surfaces genuine, interpretable patterns.
2. **Runs exploratory data analysis**: descriptive statistics, skewness, delay-rate
   breakdowns by mode and region, and a full correlation matrix.
3. **Generates seven visualizations** (histogram, boxplot, scatter plot, correlation
   heatmap, dual-axis bar/line, monthly trend line, and stacked bar chart), each chosen to
   answer a specific analytical question about cost drivers, reliability, and bottlenecks.

## Project structure

```
.
├── 01_simulate_data.py       # Generates the synthetic logistics dataset
├── 02_eda.py                 # Descriptive stats, delay rates, correlations
├── 03_visualizations.py      # Produces all 7 charts as PNGs
├── outputs/                  # Generated dataset (CSV) and chart images
├── requirements.txt
└── README.md
```

## Dataset schema

| Column | Description |
|---|---|
| `shipment_id` | Unique shipment identifier |
| `shipment_date` | Dispatch date (2025) |
| `region` | Origin region (North, South, East, West, Central) |
| `transport_mode` | Road, Rail, Air, or Sea |
| `distance_km` | Distance travelled (km) |
| `shipment_volume_kg` | Shipment weight (kg) |
| `delivery_time_days` | Total transit time (days) |
| `transportation_cost_usd` | Total transportation cost (USD) |
| `fuel_surcharge_usd` | Fuel surcharge component of cost (USD) |
| `delivery_status` | On-Time or Delayed vs. a mode-specific SLA |

## How to run

```bash
pip install -r requirements.txt

python 01_simulate_data.py       # writes outputs/logistics_dataset.csv
python 02_eda.py                 # prints summary statistics to the console
python 03_visualizations.py      # writes chart1..chart7 PNGs to outputs/
```

## Key findings

- 67.9% of shipments missed their mode-specific SLA; **Road** freight had the highest
  delay rate (76.6%) despite only mid-range cost.
- **Distance** is the strongest driver of both cost (r = 0.53) and delivery time
  (r = 0.73); shipment volume is a largely independent cost factor.
- **Air** freight costs 3–7x more than other modes but is by far the most reliable
  (lowest delay rate, tightest delivery-time spread).
- **Sea** freight is the cheapest option but the slowest and least predictable.
- Delay rates are consistent across all five regions, pointing to transport mode — not
  geography — as the main lever for improving reliability.

## Tools

Python 3, pandas, NumPy, matplotlib, seaborn.
