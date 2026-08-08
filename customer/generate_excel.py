"""
Generate professional Excel analysis workbook with pivot tables and KPI dashboard.
"""
import pandas as pd
import os

try:
    from openpyxl import Workbook
    from openpyxl.styles import (PatternFill, Font, Alignment, Border, Side,
                                  GradientFill)
    from openpyxl.chart import BarChart, LineChart, PieChart, Reference
    from openpyxl.chart.series import DataPoint
    from openpyxl.utils import get_column_letter
    from openpyxl.utils.dataframe import dataframe_to_rows
    OPENPYXL_OK = True
except ImportError:
    OPENPYXL_OK = False
    print("openpyxl not installed. Run: pip install openpyxl")

FILE_PATH = r'c:\Users\rajjj\Desktop\Internship\customer\ecommerce_customer_data_custom_ratios.csv'
OUTPUT_DIR = r'c:\Users\rajjj\Desktop\Internship\customer\analytics_output'
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("📦 Loading data...")
df = pd.read_csv(FILE_PATH)
df['Purchase Date'] = pd.to_datetime(df['Purchase Date'])
df['Month'] = df['Purchase Date'].dt.month
df['Month_Name'] = df['Purchase Date'].dt.strftime('%b')
df['Year'] = df['Purchase Date'].dt.year
df['Returns'] = pd.to_numeric(df['Returns'], errors='coerce')
bins = [0, 24, 34, 44, 54, 64, 100]
labels = ['<25', '25-34', '35-44', '45-54', '55-64', '65+']
df['Age_Group'] = pd.cut(df['Customer Age'], bins=bins, labels=labels)

# ── Aggregations ──────────────────────────────────
print("📊 Building pivot tables...")

# 1. Category summary
cat_summary = df.groupby('Product Category').agg(
    Total_Orders=('Total Purchase Amount', 'count'),
    Total_Revenue=('Total Purchase Amount', 'sum'),
    Avg_Order_Value=('Total Purchase Amount', 'mean'),
    Avg_Quantity=('Quantity', 'mean'),
    Return_Rate_Pct=('Returns', lambda x: (x == 1).mean() * 100)
).round(2).reset_index()

# 2. Monthly summary
monthly_summary = df.groupby(['Month', 'Month_Name']).agg(
    Total_Orders=('Total Purchase Amount', 'count'),
    Total_Revenue=('Total Purchase Amount', 'sum'),
    Avg_Order_Value=('Total Purchase Amount', 'mean')
).round(2).reset_index().sort_values('Month')

# 3. Age group summary
age_summary = df.groupby('Age_Group', observed=True).agg(
    Total_Orders=('Total Purchase Amount', 'count'),
    Total_Revenue=('Total Purchase Amount', 'sum'),
    Avg_Order_Value=('Total Purchase Amount', 'mean'),
    Return_Rate_Pct=('Returns', lambda x: (x == 1).mean() * 100)
).round(2).reset_index()

# 4. Payment summary
pay_summary = df.groupby('Payment Method').agg(
    Total_Orders=('Total Purchase Amount', 'count'),
    Total_Revenue=('Total Purchase Amount', 'sum'),
    Avg_Order_Value=('Total Purchase Amount', 'mean')
).round(2).reset_index().sort_values('Total_Revenue', ascending=False)

# 5. KPI cards
total_revenue = df['Total Purchase Amount'].sum()
total_orders = len(df)
unique_customers = df['Customer ID'].nunique()
avg_basket = df['Total Purchase Amount'].mean()
return_rate = df['Returns'].mean() * 100
churn_rate = df.groupby('Customer ID')['Churn'].first().mean() * 100

kpi_data = {
    'KPI': ['Total Revenue', 'Total Orders', 'Unique Customers', 'Avg Basket Size',
            'Return Rate', 'Churn Rate', 'Top Category', 'Peak Month'],
    'Value': [f"${total_revenue:,.0f}", f"{total_orders:,}", f"{unique_customers:,}",
              f"${avg_basket:,.2f}", f"{return_rate:.2f}%", f"{churn_rate:.2f}%",
              df['Product Category'].value_counts().idxmax(),
              monthly_summary.loc[monthly_summary['Total_Revenue'].idxmax(), 'Month_Name']]
}
kpi_df = pd.DataFrame(kpi_data)

# 6. Sample raw data (first 5000)
raw_sample = df.head(5000)

if not OPENPYXL_OK:
    # Fallback: just save CSVs
    cat_summary.to_csv(os.path.join(OUTPUT_DIR, 'category_summary.csv'), index=False)
    monthly_summary.to_csv(os.path.join(OUTPUT_DIR, 'monthly_summary.csv'), index=False)
    age_summary.to_csv(os.path.join(OUTPUT_DIR, 'age_summary.csv'), index=False)
    pay_summary.to_csv(os.path.join(OUTPUT_DIR, 'payment_summary.csv'), index=False)
    kpi_df.to_csv(os.path.join(OUTPUT_DIR, 'kpi_summary.csv'), index=False)
    print("✅ Summary CSVs saved (openpyxl not available)")
else:
    print("📝 Building Excel workbook...")
    wb = Workbook()

    # ── Color definitions ─────────────────────────
    NAVY       = "1A1A3E"
    PURPLE     = "4361EE"
    LIGHT_BLUE = "4CC9F0"
    PINK       = "F72585"
    GREEN_HEX  = "06D6A0"
    RED_HEX    = "EF233C"
    WHITE      = "FFFFFF"
    GRAY_BG    = "F8F9FA"
    GRAY_TEXT  = "6C757D"
    DARK_BG    = "2D2D44"

    def header_style(ws, row, col, value, bg=NAVY, fg=WHITE, bold=True, size=11):
        cell = ws.cell(row=row, column=col, value=value)
        cell.fill = PatternFill("solid", fgColor=bg)
        cell.font = Font(bold=bold, color=fg, size=size)
        cell.alignment = Alignment(horizontal='center', vertical='center')
        return cell

    def data_style(ws, row, col, value, number_fmt=None, bold=False, bg=None):
        cell = ws.cell(row=row, column=col, value=value)
        cell.alignment = Alignment(horizontal='center', vertical='center')
        if number_fmt:
            cell.number_format = number_fmt
        if bold:
            cell.font = Font(bold=True)
        if bg:
            cell.fill = PatternFill("solid", fgColor=bg)
        return cell

    thin = Side(style='thin', color="DDDDDD")
    thick = Side(style='medium', color=NAVY)
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    def apply_border(ws, min_row, max_row, min_col, max_col):
        for row in ws.iter_rows(min_row=min_row, max_row=max_row,
                                 min_col=min_col, max_col=max_col):
            for cell in row:
                cell.border = border

    # ══════════════════════════════════════════════
    # SHEET 1: KPI Dashboard
    # ══════════════════════════════════════════════
    ws_kpi = wb.active
    ws_kpi.title = "📊 KPI Dashboard"
    ws_kpi.sheet_view.showGridLines = False
    ws_kpi.column_dimensions['A'].width = 3
    ws_kpi.row_dimensions[1].height = 20

    # Title banner
    ws_kpi.merge_cells('B2:I3')
    title_cell = ws_kpi['B2']
    title_cell.value = "E-COMMERCE CUSTOMER ANALYTICS DASHBOARD"
    title_cell.fill = PatternFill("solid", fgColor=NAVY)
    title_cell.font = Font(bold=True, color=WHITE, size=18)
    title_cell.alignment = Alignment(horizontal='center', vertical='center')

    ws_kpi.merge_cells('B4:I4')
    sub_cell = ws_kpi['B4']
    sub_cell.value = f"Dataset: {total_orders:,} transactions | {unique_customers:,} customers | Data Range: 2020–2023"
    sub_cell.fill = PatternFill("solid", fgColor=PURPLE)
    sub_cell.font = Font(color=WHITE, size=11)
    sub_cell.alignment = Alignment(horizontal='center', vertical='center')

    # KPI Cards (2 rows of 4)
    kpi_cards = [
        ("💰 Total Revenue", f"${total_revenue:,.0f}", GREEN_HEX, "Primary business metric"),
        ("🛒 Total Orders", f"{total_orders:,}", PURPLE, "Transaction count"),
        ("👥 Unique Customers", f"{unique_customers:,}", LIGHT_BLUE.replace('#',''), "Customer base size"),
        ("🧺 Avg Basket Size", f"${avg_basket:,.2f}", PURPLE, "Avg revenue per transaction"),
        ("↩️ Return Rate", f"{return_rate:.2f}%", RED_HEX, "⚠️ High — needs attention"),
        ("📉 Churn Rate", f"{churn_rate:.2f}%", RED_HEX, "Customer retention concern"),
        ("⭐ Top Category", df['Product Category'].value_counts().idxmax(), GREEN_HEX, "Best-selling category"),
        ("📅 Peak Month", monthly_summary.loc[monthly_summary['Total_Revenue'].idxmax(), 'Month_Name'], GREEN_HEX, "Highest revenue month"),
    ]

    cols_per_row = 4
    start_row = 6
    card_cols = ['B', 'C', 'D', 'E', 'F', 'G', 'H', 'I']
    col_widths = [22, 22, 22, 22, 22, 22, 22, 22]
    for i, cw in enumerate(col_widths):
        ws_kpi.column_dimensions[card_cols[i]].width = cw

    for idx, (label, value, color, note) in enumerate(kpi_cards):
        row_offset = (idx // cols_per_row) * 6
        col_idx = (idx % cols_per_row) + 2  # B=2

        r = start_row + row_offset
        ws_kpi.row_dimensions[r].height   = 6
        ws_kpi.row_dimensions[r+1].height = 18
        ws_kpi.row_dimensions[r+2].height = 28
        ws_kpi.row_dimensions[r+3].height = 16
        ws_kpi.row_dimensions[r+4].height = 6

        # Fill background for all rows in this card
        for row_n in range(r, r+5):
            c = ws_kpi.cell(row=row_n, column=col_idx)
            c.fill = PatternFill("solid", fgColor=DARK_BG)

        # Icon row (r)
        icon_cell = ws_kpi.cell(row=r, column=col_idx)
        icon_cell.fill = PatternFill("solid", fgColor=DARK_BG)

        # Label row (r+1)
        lbl = ws_kpi.cell(row=r+1, column=col_idx, value=label)
        lbl.fill = PatternFill("solid", fgColor=DARK_BG)
        lbl.font = Font(color="AAAAAA", size=10)
        lbl.alignment = Alignment(horizontal='center')

        # Value row (r+2)
        val = ws_kpi.cell(row=r+2, column=col_idx, value=value)
        val.fill = PatternFill("solid", fgColor=DARK_BG)
        val.font = Font(bold=True, color=color, size=16)
        val.alignment = Alignment(horizontal='center', vertical='center')

        # Note row (r+3)
        nt = ws_kpi.cell(row=r+3, column=col_idx, value=note)
        nt.fill = PatternFill("solid", fgColor=DARK_BG)
        nt.font = Font(color="777777", size=9, italic=True)
        nt.alignment = Alignment(horizontal='center')

    # ══════════════════════════════════════════════
    # SHEET 2: Category Analysis
    # ══════════════════════════════════════════════
    ws_cat = wb.create_sheet("📦 Category Analysis")
    ws_cat.sheet_view.showGridLines = False
    ws_cat.column_dimensions['A'].width = 3

    headers = ['Product Category', 'Total Orders', 'Total Revenue ($)',
               'Avg Order Value ($)', 'Avg Quantity', 'Return Rate (%)']
    col_widths_cat = [3, 22, 16, 22, 22, 18, 18]
    for i, w in enumerate(col_widths_cat[1:], start=2):
        ws_cat.column_dimensions[get_column_letter(i)].width = w

    # Title
    ws_cat.merge_cells('B1:G1')
    t = ws_cat['B1']
    t.value = "Product Category Performance"
    t.fill = PatternFill("solid", fgColor=NAVY)
    t.font = Font(bold=True, color=WHITE, size=14)
    t.alignment = Alignment(horizontal='center', vertical='center')
    ws_cat.row_dimensions[1].height = 30

    for col_idx, h in enumerate(headers, start=2):
        header_style(ws_cat, 2, col_idx, h, bg=PURPLE)
        ws_cat.row_dimensions[2].height = 22

    for r_idx, row in enumerate(cat_summary.itertuples(index=False), start=3):
        bg = GRAY_BG if r_idx % 2 == 0 else WHITE
        ws_cat.cell(r_idx, 2, row[0]).alignment = Alignment(horizontal='left')
        ws_cat.cell(r_idx, 2).fill = PatternFill("solid", fgColor=GRAY_BG if r_idx % 2 == 0 else "FFFFFF")
        data_style(ws_cat, r_idx, 3, row[1], "#,##0")
        data_style(ws_cat, r_idx, 4, row[2], "$#,##0.00")
        data_style(ws_cat, r_idx, 5, row[3], "$#,##0.00")
        data_style(ws_cat, r_idx, 6, row[4], "0.00")
        ret_cell = data_style(ws_cat, r_idx, 7, row[5] / 100, "0.00%")
        if row[5] > 40:
            ret_cell.font = Font(bold=True, color=RED_HEX)
        ws_cat.row_dimensions[r_idx].height = 18

    apply_border(ws_cat, 2, 2 + len(cat_summary), 2, 7)

    # Bar chart - Revenue by Category
    chart_cat = BarChart()
    chart_cat.type = "col"
    chart_cat.title = "Revenue by Product Category"
    chart_cat.y_axis.title = "Revenue ($)"
    chart_cat.x_axis.title = "Category"
    chart_cat.style = 10
    data_ref = Reference(ws_cat, min_col=4, min_row=2, max_row=2+len(cat_summary))
    cats_ref = Reference(ws_cat, min_col=2, min_row=3, max_row=2+len(cat_summary))
    chart_cat.add_data(data_ref, titles_from_data=True)
    chart_cat.set_categories(cats_ref)
    chart_cat.shape = 4
    ws_cat.add_chart(chart_cat, "B10")

    # ══════════════════════════════════════════════
    # SHEET 3: Monthly Trend
    # ══════════════════════════════════════════════
    ws_monthly = wb.create_sheet("📅 Monthly Trend")
    ws_monthly.sheet_view.showGridLines = False
    ws_monthly.column_dimensions['A'].width = 3

    ws_monthly.merge_cells('B1:F1')
    t2 = ws_monthly['B1']
    t2.value = "Monthly Sales Trend"
    t2.fill = PatternFill("solid", fgColor=NAVY)
    t2.font = Font(bold=True, color=WHITE, size=14)
    t2.alignment = Alignment(horizontal='center', vertical='center')
    ws_monthly.row_dimensions[1].height = 30

    m_headers = ['Month', 'Total Orders', 'Total Revenue ($)', 'Avg Order Value ($)']
    for i, cw in enumerate([3, 14, 16, 22, 22]):
        ws_monthly.column_dimensions[get_column_letter(i+1)].width = cw

    for col_idx, h in enumerate(m_headers, start=2):
        header_style(ws_monthly, 2, col_idx, h, bg=PURPLE)
        ws_monthly.row_dimensions[2].height = 22

    for r_idx, row in enumerate(monthly_summary.itertuples(index=False), start=3):
        bg = GRAY_BG if r_idx % 2 == 0 else "FFFFFF"
        ws_monthly.cell(r_idx, 2, row[1]).fill = PatternFill("solid", fgColor=bg)
        ws_monthly.cell(r_idx, 2).alignment = Alignment(horizontal='center')
        data_style(ws_monthly, r_idx, 3, row[2], "#,##0")
        data_style(ws_monthly, r_idx, 4, row[3], "$#,##0.00")
        data_style(ws_monthly, r_idx, 5, row[4], "$#,##0.00")
        ws_monthly.row_dimensions[r_idx].height = 18

    apply_border(ws_monthly, 2, 13, 2, 5)

    # Line chart
    lc = LineChart()
    lc.title = "Monthly Revenue Trend"
    lc.y_axis.title = "Revenue ($)"
    lc.x_axis.title = "Month"
    lc.style = 10
    data_ref2 = Reference(ws_monthly, min_col=4, min_row=2, max_row=14)
    cats_ref2 = Reference(ws_monthly, min_col=2, min_row=3, max_row=14)
    lc.add_data(data_ref2, titles_from_data=True)
    lc.set_categories(cats_ref2)
    ws_monthly.add_chart(lc, "B16")

    # ══════════════════════════════════════════════
    # SHEET 4: Age Group Analysis
    # ══════════════════════════════════════════════
    ws_age = wb.create_sheet("👥 Age Analysis")
    ws_age.sheet_view.showGridLines = False
    ws_age.column_dimensions['A'].width = 3

    ws_age.merge_cells('B1:F1')
    t3 = ws_age['B1']
    t3.value = "Customer Age Group Analysis"
    t3.fill = PatternFill("solid", fgColor=NAVY)
    t3.font = Font(bold=True, color=WHITE, size=14)
    t3.alignment = Alignment(horizontal='center', vertical='center')
    ws_age.row_dimensions[1].height = 30

    a_headers = ['Age Group', 'Total Orders', 'Total Revenue ($)', 'Avg Order Value ($)', 'Return Rate (%)']
    for i, cw in enumerate([3, 14, 16, 22, 22, 18]):
        ws_age.column_dimensions[get_column_letter(i+1)].width = cw

    for col_idx, h in enumerate(a_headers, start=2):
        header_style(ws_age, 2, col_idx, h, bg=PURPLE)

    for r_idx, row in enumerate(age_summary.itertuples(index=False), start=3):
        bg = GRAY_BG if r_idx % 2 == 0 else "FFFFFF"
        ws_age.cell(r_idx, 2, str(row[0])).fill = PatternFill("solid", fgColor=bg)
        ws_age.cell(r_idx, 2).alignment = Alignment(horizontal='center')
        data_style(ws_age, r_idx, 3, row[1], "#,##0")
        data_style(ws_age, r_idx, 4, row[2], "$#,##0.00")
        data_style(ws_age, r_idx, 5, row[3], "$#,##0.00")
        data_style(ws_age, r_idx, 6, row[4] / 100, "0.00%")
        ws_age.row_dimensions[r_idx].height = 18

    apply_border(ws_age, 2, 8, 2, 6)

    # ══════════════════════════════════════════════
    # SHEET 5: Raw Data Sample
    # ══════════════════════════════════════════════
    ws_raw = wb.create_sheet("📋 Raw Data (5K Sample)")
    ws_raw.sheet_view.showGridLines = False

    for col_idx, col_name in enumerate(raw_sample.columns, start=1):
        header_style(ws_raw, 1, col_idx, col_name, bg=NAVY)
        ws_raw.column_dimensions[get_column_letter(col_idx)].width = 20

    for r_idx, row in enumerate(raw_sample.itertuples(index=False), start=2):
        for col_idx, val in enumerate(row, start=1):
            ws_raw.cell(r_idx, col_idx, val)
            if r_idx % 2 == 0:
                ws_raw.cell(r_idx, col_idx).fill = PatternFill("solid", fgColor=GRAY_BG)
        ws_raw.row_dimensions[r_idx].height = 16

    out_path = os.path.join(OUTPUT_DIR, 'ecommerce_analysis.xlsx')
    wb.save(out_path)
    print(f"✅ Excel workbook saved: {out_path}")
