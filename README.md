# E-Commerce Customer Analytics

An analytics project for exploring e-commerce transactions, customer behavior, sales performance, returns, and churn. It includes a browser-based dashboard, Python analysis and reporting scripts, SQL query examples, and a Power BI implementation guide.

## Project Overview

The project analyzes a transaction dataset spanning 2020–2023. The included data contains 250,000 transactions across four product categories: Books, Clothing, Electronics, and Home.

Analysis areas include:

- Revenue, order volume, and monthly and quarterly sales trends
- Product category and payment method performance
- Customer activity by age group and gender
- Return rates and churn indicators
- Purchase quantity and transaction value relationships
- Data quality checks and summary KPIs

## Open the Dashboard

The static dashboard is ready to view and does not require Python:

1. Open `customer/live_dashboard.html` in a web browser, or use **Open in Default Browser** from the VS Code Explorer.
2. Use the dashboard filters and transaction table to explore the included data snapshot.

The dashboard loads Chart.js and fonts from external CDNs, so an internet connection is needed for all visual assets to appear. Its data is embedded in the HTML; changing the CSV does not automatically refresh the dashboard.

## Repository Contents

| Path | Purpose |
|---|---|
| `customer/ecommerce_customer_data_custom_ratios.csv` | Source transaction dataset |
| `customer/live_dashboard.html` | Static, interactive browser dashboard |
| `customer/dashboard.py` | Interactive Plotly Dash application |
| `customer/write_dashboard.py` | Writes the static HTML dashboard |
| `customer/dashboard_data.json` | Precomputed dashboard summaries and sample records |
| `customer/extract_dashboard_data.py` | Builds dashboard summary data from the CSV |
| `customer/analyze_data.py` | Pandas-based summary analysis |
| `customer/analyze_data_standard.py` | Standard-library analysis alternative |
| `customer/professional_eda.py` | EDA, KPI report, and chart generation |
| `customer/generate_excel.py` | Excel workbook and summary report generation |
| `customer/analysis_queries.sql` | SQL setup and analysis query library |
| `customer/powerbi_guide.md` | Power BI import, modeling, measures, and layout guidance |
| `customer/analytics_output/` | Existing KPI and analytics outputs |

## Run the Python Analysis

Use Python 3. Install the packages used by the Pandas analyses, dashboard, charts, and Excel workbook:

```bash
python -m pip install pandas numpy matplotlib seaborn scipy plotly dash openpyxl
```

Several scripts currently contain absolute Windows paths for the CSV, output directory, or generated dashboard. Before running them on another machine, update those path constants to point to the files in this repository. Then run the desired script from the repository root, for example:

```bash
python customer/analyze_data.py
python customer/professional_eda.py
python customer/generate_excel.py
```

`professional_eda.py` writes KPI and chart files to `customer/analytics_output/`. `generate_excel.py` writes `ecommerce_analysis.xlsx` there when `openpyxl` is installed; otherwise, it writes summary CSV files. The existing outputs are provided in the repository as examples.

To run the interactive Dash application after configuring its CSV path, use:

```bash
python customer/dashboard.py
```

Then open `http://127.0.0.1:8050` in a browser.

## Data Fields

The source CSV includes customer identifiers and demographics, purchase dates, product categories and prices, quantities, total purchase amounts, payment methods, returns, and churn labels. The analysis scripts use these fields to calculate sales and customer metrics; the SQL guide contains example table setup and queries.

## Notes

- The static HTML dashboard and generated JSON are separate artifacts. Refreshing one does not automatically update the other.
- The Python scripts are useful starting points, but the hard-coded paths should be made relative or configurable for portable use.
- See `customer/powerbi_guide.md` for steps to build a Power BI report from the CSV.