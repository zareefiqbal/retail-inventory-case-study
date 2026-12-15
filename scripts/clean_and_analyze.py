import numpy as np
import pandas as pd

raw = pd.read_csv("raw_data/retail_store_inventory.csv")
print("Shape:", raw.shape)
print("Missing values:\n", raw.isna().sum())
print("Duplicate rows:", raw.duplicated().sum())

df = raw.copy()
df["Date"] = pd.to_datetime(df["Date"])
df["forecast_error"] = df["Units Sold"] - df["Demand Forecast"]
df["abs_forecast_error"] = np.abs(df["forecast_error"])
df["stockout_risk"] = np.where(df["Units Sold"] >= df["Inventory Level"], 1, 0)
df["net_stock_gap"] = df["Inventory Level"] + df["Units Ordered"] - df["Demand Forecast"]

summary = (
    df.groupby(["Category", "Region", "Seasonality"], as_index=False)
    .agg(
        records=("Date", "count"),
        avg_inventory=("Inventory Level", "mean"),
        avg_units_sold=("Units Sold", "mean"),
        avg_units_ordered=("Units Ordered", "mean"),
        mae=("abs_forecast_error", "mean"),
        stockout_risk_rate=("stockout_risk", "mean"),
    )
)

print("\nTop 10 segments by stockout risk rate:")
print(summary.sort_values("stockout_risk_rate", ascending=False).head(10).to_string(index=False))

df.to_csv("cleaned_data/retail_inventory_cleaned.csv", index=False)
summary.to_csv("cleaned_data/category_region_season_summary.csv", index=False)
