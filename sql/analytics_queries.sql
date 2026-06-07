-- ====================================================================
-- Analytics Queries: finpay_analytics
-- Pine Labs Transaction Failure Prediction System
-- ====================================================================

USE finpay_analytics;

-- --------------------------------------------------------------------
-- Query 1: Bank-wise Success Rate
-- Purpose: Identify banks with highest and lowest transaction success rates
-- --------------------------------------------------------------------
SELECT
    b.bank_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
FROM transactions t
JOIN banks b ON t.bank_id = b.bank_id
GROUP BY b.bank_name
ORDER BY success_rate DESC;


-- --------------------------------------------------------------------
-- Query 2: Payment Mode-wise Failure Rate
-- Purpose: Compare failure rates between UPI, Cards, Wallets, and Net Banking
-- --------------------------------------------------------------------
SELECT
    pm.payment_mode_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
JOIN payment_modes pm ON t.payment_mode_id = pm.payment_mode_id
GROUP BY pm.payment_mode_name
ORDER BY failure_rate DESC;


-- --------------------------------------------------------------------
-- Query 3: Hourly Failure Analysis
-- Purpose: Identify hourly traffic patterns and peak failure times
-- --------------------------------------------------------------------
SELECT
    HOUR(t.transaction_timestamp) as transaction_hour,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
GROUP BY HOUR(t.transaction_timestamp)
ORDER BY transaction_hour;


-- --------------------------------------------------------------------
-- Query 4: Merchant Category Analysis
-- Purpose: Analyze transaction volume and success rates by industry vertical
-- --------------------------------------------------------------------
SELECT
    m.merchant_category,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
GROUP BY m.merchant_category
ORDER BY success_rate DESC;


-- --------------------------------------------------------------------
-- Query 5: Top 10 Merchants by Revenue
-- Purpose: Find high-value merchants contributing to the platform's volume
-- --------------------------------------------------------------------
SELECT
    m.merchant_name,
    m.merchant_category,
    ROUND(SUM(t.transaction_amount), 2) as total_revenue
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.transaction_status = 'Success'
GROUP BY m.merchant_name, m.merchant_category
ORDER BY total_revenue DESC
LIMIT 10;


-- --------------------------------------------------------------------
-- Query 6: Top 10 Merchants by Failure Count
-- Purpose: Identify merchants encountering the most payment failures
-- --------------------------------------------------------------------
SELECT
    m.merchant_name,
    m.merchant_category,
    COUNT(t.transaction_id) as failed_transaction_count
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.transaction_status = 'Failure'
GROUP BY m.merchant_name, m.merchant_category
ORDER BY failed_transaction_count DESC
LIMIT 10;


-- --------------------------------------------------------------------
-- Query 7: Business Impact: Revenue Lost Due to Failures
-- Purpose: Calculate direct financial impact of failures by merchant category
-- --------------------------------------------------------------------
SELECT
    m.merchant_category,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN t.transaction_amount ELSE 0 END), 2) as revenue_lost_inr,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN t.transaction_amount ELSE 0 END), 2) as revenue_realized_inr,
    ROUND(
        SUM(CASE WHEN t.transaction_status = 'Failure' THEN t.transaction_amount ELSE 0 END) * 100.0 / 
        SUM(t.transaction_amount), 2
    ) as pct_revenue_lost
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
GROUP BY m.merchant_category
ORDER BY revenue_lost_inr DESC;


-- --------------------------------------------------------------------
-- Query 8: Running Average Transaction Amount (Window Function)
-- Purpose: Fetch a rolling average of the customer's last 5 transactions
-- --------------------------------------------------------------------
SELECT
    t.transaction_id,
    c.customer_name,
    t.transaction_timestamp,
    t.transaction_amount,
    ROUND(
        AVG(t.transaction_amount) OVER (
            PARTITION BY t.customer_id 
            ORDER BY t.transaction_timestamp 
            ROWS BETWEEN 4 PRECEDING AND CURRENT ROW
        ), 2
    ) as running_avg_last_5_tx
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
ORDER BY c.customer_name, t.transaction_timestamp
LIMIT 30;


-- --------------------------------------------------------------------
-- Query 9: Previous Transaction Failure Detection (LAG Window Function)
-- Purpose: Check if the customer's immediate previous transaction was a failure
-- --------------------------------------------------------------------
SELECT
    t.transaction_id,
    c.customer_name,
    t.transaction_timestamp,
    t.transaction_amount,
    t.transaction_status,
    LAG(t.transaction_status, 1) OVER (
        PARTITION BY t.customer_id 
        ORDER BY t.transaction_timestamp
    ) as previous_transaction_status
FROM transactions t
JOIN customers c ON t.customer_id = c.customer_id
ORDER BY c.customer_name, t.transaction_timestamp
LIMIT 30;


-- --------------------------------------------------------------------
-- Query 10: Top 3 Merchants Per City Tier by Revenue (DENSE_RANK)
-- Purpose: Showcase ranking inside partitions using CTEs
-- --------------------------------------------------------------------
WITH merchant_revenue AS (
    SELECT
        m.merchant_name,
        cm.city_tier,
        SUM(t.transaction_amount) as total_revenue,
        DENSE_RANK() OVER (
            PARTITION BY cm.city_tier 
            ORDER BY SUM(t.transaction_amount) DESC
        ) as revenue_rank
    FROM transactions t
    JOIN merchants m ON t.merchant_id = m.merchant_id
    JOIN city_master cm ON m.city_id = cm.city_id
    WHERE t.transaction_status = 'Success'
    GROUP BY m.merchant_name, cm.city_tier
)
SELECT
    city_tier,
    revenue_rank,
    merchant_name,
    ROUND(total_revenue, 2) as total_revenue
FROM merchant_revenue
WHERE revenue_rank <= 3
ORDER BY city_tier, revenue_rank;
