-- ============================================================
-- E-Commerce Customer Data Analysis — SQL Query Library
-- Compatible with: SQLite, MySQL, PostgreSQL (minor adjustments)
-- Dataset: ecommerce_customer_data_custom_ratios
-- ============================================================

-- ─────────────────────────────────────────────────────────────
-- SECTION 0: TABLE SETUP (SQLite example)
-- ─────────────────────────────────────────────────────────────

CREATE TABLE IF NOT EXISTS ecommerce (
    customer_id         INTEGER,
    purchase_date       TEXT,
    product_category    TEXT,
    product_price       REAL,
    quantity            INTEGER,
    total_purchase_amount REAL,
    payment_method      TEXT,
    customer_age        INTEGER,
    returns             REAL,
    customer_name       TEXT,
    age                 INTEGER,
    gender              TEXT,
    churn               INTEGER
);

-- ─────────────────────────────────────────────────────────────
-- SECTION 1: KPI SUMMARY
-- ─────────────────────────────────────────────────────────────

-- Overall Business KPIs
SELECT
    COUNT(*)                                              AS total_orders,
    COUNT(DISTINCT customer_id)                           AS unique_customers,
    ROUND(SUM(total_purchase_amount), 2)                  AS total_revenue,
    ROUND(AVG(total_purchase_amount), 2)                  AS avg_basket_size,
    ROUND(SUM(total_purchase_amount) / COUNT(DISTINCT customer_id), 2) AS avg_revenue_per_customer,
    ROUND(AVG(quantity), 2)                               AS avg_quantity_per_order,
    ROUND(AVG(CASE WHEN returns = 1.0 THEN 1.0 ELSE 0.0 END) * 100, 2) AS return_rate_pct
FROM ecommerce;


-- ─────────────────────────────────────────────────────────────
-- SECTION 2: PRODUCT CATEGORY ANALYSIS
-- ─────────────────────────────────────────────────────────────

-- Revenue and Order Volume by Category
SELECT
    product_category,
    COUNT(*)                                   AS total_orders,
    ROUND(SUM(total_purchase_amount), 2)       AS total_revenue,
    ROUND(AVG(total_purchase_amount), 2)       AS avg_order_value,
    ROUND(AVG(quantity), 2)                    AS avg_quantity,
    ROUND(SUM(total_purchase_amount) * 100.0 /
          (SELECT SUM(total_purchase_amount) FROM ecommerce), 2) AS revenue_share_pct
FROM ecommerce
GROUP BY product_category
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- SECTION 3: MONTHLY SALES TREND
-- ─────────────────────────────────────────────────────────────

-- Revenue and Orders by Month (all years combined)
SELECT
    CAST(STRFTIME('%m', purchase_date) AS INTEGER)  AS month_num,
    CASE CAST(STRFTIME('%m', purchase_date) AS INTEGER)
        WHEN 1  THEN 'January'   WHEN 2  THEN 'February' WHEN 3  THEN 'March'
        WHEN 4  THEN 'April'     WHEN 5  THEN 'May'      WHEN 6  THEN 'June'
        WHEN 7  THEN 'July'      WHEN 8  THEN 'August'   WHEN 9  THEN 'September'
        WHEN 10 THEN 'October'   WHEN 11 THEN 'November' WHEN 12 THEN 'December'
    END                                             AS month_name,
    COUNT(*)                                        AS total_orders,
    ROUND(SUM(total_purchase_amount), 2)            AS total_revenue,
    ROUND(AVG(total_purchase_amount), 2)            AS avg_order_value
FROM ecommerce
GROUP BY month_num
ORDER BY month_num;

-- Year-over-Year Revenue Comparison
SELECT
    STRFTIME('%Y', purchase_date) AS year,
    ROUND(SUM(total_purchase_amount), 2)     AS total_revenue,
    COUNT(*)                                 AS total_orders,
    COUNT(DISTINCT customer_id)              AS unique_customers
FROM ecommerce
GROUP BY year
ORDER BY year;


-- ─────────────────────────────────────────────────────────────
-- SECTION 4: RETURNS ANALYSIS
-- ─────────────────────────────────────────────────────────────

-- Return Rate by Product Category
SELECT
    product_category,
    COUNT(*)                                                      AS total_orders,
    SUM(CASE WHEN returns = 1.0 THEN 1 ELSE 0 END)              AS total_returns,
    ROUND(
        SUM(CASE WHEN returns = 1.0 THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2)                                            AS return_rate_pct,
    ROUND(
        SUM(CASE WHEN returns = 1.0 THEN total_purchase_amount ELSE 0 END), 2
    )                                                             AS lost_revenue_from_returns
FROM ecommerce
WHERE returns IS NOT NULL
GROUP BY product_category
ORDER BY return_rate_pct DESC;

-- Return Rate by Payment Method
SELECT
    payment_method,
    COUNT(*)                                                      AS total_orders,
    ROUND(
        SUM(CASE WHEN returns = 1.0 THEN 1 ELSE 0 END) * 100.0
        / COUNT(*), 2)                                            AS return_rate_pct
FROM ecommerce
WHERE returns IS NOT NULL
GROUP BY payment_method
ORDER BY return_rate_pct DESC;


-- ─────────────────────────────────────────────────────────────
-- SECTION 5: CHURN ANALYSIS
-- ─────────────────────────────────────────────────────────────

-- Churn Rate Overall
SELECT
    COUNT(DISTINCT customer_id)                                 AS total_customers,
    SUM(churn)                                                  AS churned_customers,
    ROUND(SUM(churn) * 100.0 / COUNT(DISTINCT customer_id), 2) AS churn_rate_pct
FROM (
    SELECT customer_id, MAX(churn) AS churn FROM ecommerce GROUP BY customer_id
) customer_churn;

-- Churn Rate by Age Group
SELECT
    CASE
        WHEN customer_age < 25 THEN '<25'
        WHEN customer_age < 35 THEN '25-34'
        WHEN customer_age < 45 THEN '35-44'
        WHEN customer_age < 55 THEN '45-54'
        WHEN customer_age < 65 THEN '55-64'
        ELSE '65+'
    END AS age_group,
    COUNT(DISTINCT customer_id)                                  AS customers,
    SUM(churn)                                                   AS churned,
    ROUND(SUM(churn) * 100.0 / COUNT(DISTINCT customer_id), 2)  AS churn_rate_pct
FROM (
    SELECT customer_id, customer_age, MAX(churn) AS churn FROM ecommerce GROUP BY customer_id
) t
GROUP BY age_group
ORDER BY churn_rate_pct DESC;

-- Churn Rate by Payment Method (most used per customer)
SELECT
    payment_method,
    COUNT(DISTINCT customer_id)                                  AS customers,
    ROUND(AVG(churn) * 100, 2)                                  AS churn_rate_pct
FROM ecommerce
GROUP BY payment_method
ORDER BY churn_rate_pct DESC;


-- ─────────────────────────────────────────────────────────────
-- SECTION 6: CUSTOMER LIFETIME VALUE (CLV)
-- ─────────────────────────────────────────────────────────────

-- Top 20 Highest Value Customers
SELECT
    customer_id,
    customer_name,
    customer_age,
    COUNT(*)                                   AS total_orders,
    ROUND(SUM(total_purchase_amount), 2)       AS total_spend,
    ROUND(AVG(total_purchase_amount), 2)       AS avg_order_value,
    SUM(CASE WHEN returns = 1.0 THEN 1 ELSE 0 END) AS total_returns,
    MAX(churn)                                 AS churned
FROM ecommerce
GROUP BY customer_id
ORDER BY total_spend DESC
LIMIT 20;

-- CLV by Segment (quartile-based)
WITH customer_clv AS (
    SELECT
        customer_id,
        ROUND(SUM(total_purchase_amount), 2) AS total_spend,
        COUNT(*) AS num_orders,
        MAX(churn) AS churn_flag
    FROM ecommerce
    GROUP BY customer_id
),
quartiles AS (
    SELECT
        NTILE(4) OVER (ORDER BY total_spend) AS segment_rank,
        customer_id, total_spend, num_orders, churn_flag
    FROM customer_clv
)
SELECT
    CASE segment_rank
        WHEN 1 THEN 'Low Value'
        WHEN 2 THEN 'Mid Value'
        WHEN 3 THEN 'High Value'
        WHEN 4 THEN 'VIP'
    END AS clv_segment,
    COUNT(*) AS num_customers,
    ROUND(AVG(total_spend), 2) AS avg_clv,
    ROUND(AVG(num_orders), 1) AS avg_orders,
    ROUND(AVG(churn_flag) * 100, 2) AS churn_rate_pct
FROM quartiles
GROUP BY segment_rank
ORDER BY segment_rank;


-- ─────────────────────────────────────────────────────────────
-- SECTION 7: PAYMENT METHOD ANALYSIS
-- ─────────────────────────────────────────────────────────────

SELECT
    payment_method,
    COUNT(*)                                             AS total_orders,
    COUNT(DISTINCT customer_id)                          AS unique_customers,
    ROUND(SUM(total_purchase_amount), 2)                 AS total_revenue,
    ROUND(AVG(total_purchase_amount), 2)                 AS avg_order_value,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ecommerce), 2
    )                                                    AS order_share_pct
FROM ecommerce
GROUP BY payment_method
ORDER BY total_revenue DESC;


-- ─────────────────────────────────────────────────────────────
-- SECTION 8: GENDER ANALYSIS
-- ─────────────────────────────────────────────────────────────

SELECT
    gender,
    COUNT(DISTINCT customer_id)                          AS unique_customers,
    COUNT(*)                                             AS total_orders,
    ROUND(SUM(total_purchase_amount), 2)                 AS total_revenue,
    ROUND(AVG(total_purchase_amount), 2)                 AS avg_order_value,
    ROUND(AVG(CASE WHEN returns = 1.0 THEN 1.0 ELSE 0.0 END) * 100, 2) AS return_rate_pct,
    ROUND(AVG(churn) * 100, 2)                           AS churn_rate_pct
FROM ecommerce
GROUP BY gender
ORDER BY total_revenue DESC;
