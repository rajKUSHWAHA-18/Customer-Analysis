# Power BI Professional Dashboard Guide
# E-Commerce Customer Analytics

## 1. DATA IMPORT STEPS

### Step 1 — Import CSV into Power BI
1. Open Power BI Desktop
2. Click **Get Data → Text/CSV**
3. Select `ecommerce_customer_data_custom_ratios.csv`
4. Click **Transform Data** to open Power Query Editor

### Step 2 — Power Query Transformations
In Power Query Editor, apply these transformations:

```
// Change column types
- Purchase Date     → Date/Time
- Product Price     → Decimal Number
- Quantity          → Whole Number
- Total Purchase Amount → Decimal Number
- Customer Age      → Whole Number
- Returns           → Decimal Number (handle nulls → replace with 0)
- Churn             → Whole Number

// Add calculated columns
- Year          = Date.Year([Purchase Date])
- Month Number  = Date.Month([Purchase Date])
- Month Name    = Date.ToText([Purchase Date], "MMM")
- Age Group     = if [Customer Age] < 25 then "<25"
                  else if [Customer Age] < 35 then "25-34"
                  else if [Customer Age] < 45 then "35-44"
                  else if [Customer Age] < 55 then "45-54"
                  else if [Customer Age] < 65 then "55-64"
                  else "65+"
```

---

## 2. DATA MODEL SCHEMA

```
FACT TABLE: ecommerce_transactions
├── Customer ID (FK → DIM_Customers)
├── Purchase Date (FK → DIM_Date)
├── Product Category (FK → DIM_Products)
├── Total Purchase Amount
├── Quantity
├── Product Price
├── Returns
└── Payment Method

DIMENSION TABLE: DIM_Customers
├── Customer ID (PK)
├── Customer Name
├── Customer Age
├── Age Group
├── Gender
└── Churn

DIMENSION TABLE: DIM_Date
├── Date (PK)
├── Year
├── Quarter
├── Month Number
├── Month Name
└── Week Number

DIMENSION TABLE: DIM_Products
├── Product Category (PK)
└── Category Group
```

---

## 3. DAX MEASURES

Paste all these into a dedicated "Measures" table in Power BI:

```dax
// ─── REVENUE MEASURES ────────────────────────────────
Total Revenue =
    SUM(ecommerce[Total Purchase Amount])

Revenue YTD =
    TOTALYTD([Total Revenue], 'DIM_Date'[Date])

Revenue MOM Change % =
    VAR CurrentMonth = [Total Revenue]
    VAR PrevMonth = CALCULATE([Total Revenue],
                   DATEADD('DIM_Date'[Date], -1, MONTH))
    RETURN DIVIDE(CurrentMonth - PrevMonth, PrevMonth, 0)

Avg Basket Size =
    AVERAGE(ecommerce[Total Purchase Amount])

// ─── ORDER MEASURES ──────────────────────────────────
Total Orders =
    COUNTROWS(ecommerce)

Unique Customers =
    DISTINCTCOUNT(ecommerce[Customer ID])

Avg Orders Per Customer =
    DIVIDE([Total Orders], [Unique Customers])

// ─── RETURN MEASURES ─────────────────────────────────
Total Returns =
    CALCULATE(COUNTROWS(ecommerce),
              ecommerce[Returns] = 1)

Return Rate % =
    DIVIDE([Total Returns], [Total Orders], 0) * 100

Returned Revenue Lost =
    CALCULATE(SUM(ecommerce[Total Purchase Amount]),
              ecommerce[Returns] = 1)

// ─── CHURN MEASURES ──────────────────────────────────
Churned Customers =
    CALCULATE(
        DISTINCTCOUNT(ecommerce[Customer ID]),
        FILTER(ecommerce, ecommerce[Churn] = 1)
    )

Churn Rate % =
    DIVIDE([Churned Customers], [Unique Customers], 0) * 100

// ─── CLV MEASURES ────────────────────────────────────
Customer Lifetime Value =
    DIVIDE([Total Revenue], [Unique Customers])

High Value Customer Count =
    COUNTROWS(
        FILTER(
            ADDCOLUMNS(
                VALUES(ecommerce[Customer ID]),
                "Spend", CALCULATE(SUM(ecommerce[Total Purchase Amount]))
            ),
            [Spend] > AVERAGEX(VALUES(ecommerce[Customer ID]),
                      CALCULATE(SUM(ecommerce[Total Purchase Amount]))) * 1.5
        )
    )

// ─── CATEGORY MEASURES ───────────────────────────────
Category Revenue Share % =
    DIVIDE([Total Revenue],
           CALCULATE([Total Revenue], ALL(ecommerce[Product Category])), 0) * 100

Top Category =
    CALCULATE(
        FIRSTNONBLANK(ecommerce[Product Category], 1),
        TOPN(1,
             SUMMARIZE(ecommerce, ecommerce[Product Category],
                       "Rev", SUM(ecommerce[Total Purchase Amount])),
             [Rev], DESC)
    )

// ─── PAYMENT MEASURES ────────────────────────────────
Top Payment Method =
    CALCULATE(
        FIRSTNONBLANK(ecommerce[Payment Method], 1),
        TOPN(1,
             SUMMARIZE(ecommerce, ecommerce[Payment Method],
                       "Cnt", COUNT(ecommerce[Payment Method])),
             [Cnt], DESC)
    )
```

---

## 4. RECOMMENDED DASHBOARD LAYOUT (3 Pages)

### Page 1: Executive Overview
| Visual | Data | Position |
|---|---|---|
| KPI Cards (4) | Revenue, Orders, Customers, Avg Basket | Top Row |
| KPI Cards (2) | Return Rate, Churn Rate | Top Row |
| Line Chart | Monthly Revenue Trend | Center Left |
| Donut Chart | Category Revenue Share | Center Right |
| Bar Chart | Top Categories by Volume | Bottom Left |
| Slicer | Year, Product Category | Right Panel |

### Page 2: Customer Intelligence
| Visual | Data | Position |
|---|---|---|
| Clustered Bar | Avg Basket by Age Group | Top Left |
| Pie Chart | Churn vs Retained | Top Right |
| Bar Chart | Churn Rate by Age Group | Middle Left |
| Bar Chart | Churn Rate by Payment Method | Middle Right |
| Matrix Table | Age Group × Category Breakdown | Bottom |
| Slicer | Gender, Payment Method | Right Panel |

### Page 3: Operations & Returns
| Visual | Data | Position |
|---|---|---|
| KPI Cards | Total Returns, Return Rate, Revenue Lost | Top Row |
| Stacked Bar | Returns vs Non-Returns by Category | Center Left |
| Bar Chart | Return Rate by Category | Center Right |
| Scatter Plot | Revenue vs Return Rate (per category) | Bottom Left |
| Table | Detailed metrics by category | Bottom Right |

---

## 5. VISUAL FORMATTING TIPS

### Color Theme (Dark Mode)
```
Background:     #0F0F1A
Card Color:     #1A1A2E
Primary Blue:   #4361EE
Accent Pink:    #F72585
Success Green:  #06D6A0
Warning Red:    #EF233C
Text Color:     #E0E0E0
```

### KPI Card Formatting
- Enable **Conditional Formatting** on Return Rate (> 35% = Red)
- Enable **Conditional Formatting** on Churn Rate (> 15% = Red)
- Use **Callout value** format for KPI cards

### Slicers
- Use **Dropdown** style for Year, Payment Method
- Use **Tile** style for Product Category, Age Group

---

## 6. POWER BI SERVICE PUBLISHING
1. Click **File → Publish → Publish to Power BI**
2. Select workspace: "Internship Analytics"
3. Enable **Auto-refresh** (daily at 6 AM)
4. Share with stakeholders via workspace link
5. Enable **Row Level Security** if needed
