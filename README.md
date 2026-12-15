# Retail Inventory Stockout Risk & Forecast Accuracy (2022–2024)

**Interactive Dashboard:** [View on Tableau Public](https://public.tableau.com/app/profile/zareef.iqbal7239/viz/retail_inventory_dashboard/Retail_Inventory_Dashboard)

![Retail Inventory Stockout Risk and Forecast Accuracy Dashboard](visuals/retail_inventory_dashboard.png)

## 1. Business Task
Acting as a junior data analyst supporting a retail operations team, I evaluated daily store-level inventory, demand forecasts, sales, and replenishment orders across five product categories and four regions. The goal was to pinpoint which category, region, and season combinations carry the highest stockout risk and forecast error so buyers can prioritize safety-stock adjustments before peak demand.

## 2. Data Sources & ROCCC Evaluation
- **Source:** [Retail Store Inventory Forecasting Dataset (Kaggle)](https://www.kaggle.com/datasets/anirudhchauhan/retail-store-inventory-forecasting-dataset) (`raw_data/retail_store_inventory.csv`)
- **Scope:** 73,100 daily records covering January 1, 2022 through January 1, 2024 across 15 fields (`Clothing`, `Electronics`, `Furniture`, `Groceries`, and `Toys` across `North`, `South`, `East`, and `West`).
- **ROCCC Check:**
  - **Reliable & Original:** Internally consistent schema with zero missing values or duplicate rows, though values are synthetically generated rather than live POS logs.
  - **Comprehensive & Cited:** Covers two full years across all four seasons with public Kaggle attribution.
  - **Current:** Ends January 1, 2024, so findings serve as a historical baseline rather than real-time 2026 store traffic.
- **Privacy & Limitations:** Contains zero personal customer or employee data. Because the dataset is evenly generated synthetic data, averages sit within a tight band across categories and seasons; real retail chains exhibit sharper holiday spikes and SKU-level skew.

## 3. Data Cleaning & Preparation Log
1. Preserved the untouched download in `raw_data/retail_store_inventory.csv` and ran all checks on copies inside `cleaned_data/`.
2. **Excel (`cleaned_data/retail_inventory_working.xlsx`):** Verified column headers and category spellings (`Clothing`, `Electronics`, `Furniture`, `Groceries`, `Toys`) with filters and built a `Category_Season_Pivot` table comparing average daily `Units Sold` and `Inventory Level`.
3. **Python (`scripts/clean_and_analyze.py` using `pandas` and `NumPy`):**
   - Confirmed shape `(73100, 15)`, `0` missing values, and `0` duplicate rows.
   - Parsed `Date` into datetime format.
   - Engineered `forecast_error` (`Units Sold - Demand Forecast`), `abs_forecast_error` (`|forecast_error|`), `stockout_risk` (`1` when `Units Sold >= Inventory Level`, else `0`), and `net_stock_gap` (`Inventory Level + Units Ordered - Demand Forecast`).
   - Exported `cleaned_data/retail_inventory_cleaned.csv` and the 80-row aggregated summary `cleaned_data/category_region_season_summary.csv`.

## 4. Analysis Summary
Daily sales averaged roughly 135–141 units against 271–279 units of inventory across categories and seasons. At the individual category-region-season level, the highest stockout-risk segments were:

| Category | Region | Seasonality | Records | Avg Inventory | Avg Units Sold | MAE (Units/Day) | Stockout Risk Rate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toys | West | Summer | 895 | 274.64 | 134.07 | 8.48 | 1.12% |
| Toys | East | Winter | 912 | 280.62 | 136.20 | 8.40 | 0.99% |
| Toys | South | Winter | 926 | 265.06 | 132.21 | 8.21 | 0.97% |
| Furniture | South | Winter | 960 | 276.15 | 136.09 | 8.35 | 0.94% |
| Electronics | West | Winter | 886 | 267.54 | 131.62 | 8.07 | 0.90% |

## 5. Key Visual Findings
- **Seasonal stockout risk:** Averaged across all four regions, **Furniture in Winter (`0.81%`)** and **Toys in Winter (`0.76%`)** show the highest stockout risk rates, while single-segment risk peaks in **Toys — West — Summer (`1.12%`)**.
- **Regional forecast accuracy:** Mean absolute forecast error stays nearly flat across all four regions: **South (`8.3733`)**, **West (`8.3721`)**, **North (`8.3442`)**, and **East (`8.2648`)** units per day.
- **Order volume vs. error:** Across all 80 category-region-season groups (`105–115` average daily units ordered), placing larger daily orders does not correspond to higher forecast error.

## 6. Additional Deliverables for Further Exploration
- Supplier lead-time and late-delivery logs to calculate true reorder points.
- Unit holding costs and stockout margin loss to weigh safety-stock expense against missed sales.
- Physical cycle-count discrepancy logs to separate true demand spikes from inventory shrinkage or receiving errors.

## 7. Recommendations & Next Steps
- **Run a targeted 60-day buffer pilot:** Regional buyers should test modest safety-stock increases on **Winter Furniture**, **Winter Toys**, and **West Summer Toys** rather than raising inventory chain-wide.
- **Track two balancing metrics:** Review stockout-risk rate alongside ending overstock before expanding any buffer adjustment across all regions.
