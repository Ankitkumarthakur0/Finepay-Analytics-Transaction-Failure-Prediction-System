-- ====================================================================
-- SQL Views for Power BI Integration
-- Pine Labs Transaction Failure Prediction System
-- ====================================================================

USE finpay_analytics;

-- Drop views if they already exist
DROP VIEW IF EXISTS view_bank_success_rates;
DROP VIEW IF EXISTS view_payment_mode_failure_rates;
DROP VIEW IF EXISTS view_hourly_failure_trend;
DROP VIEW IF EXISTS view_merchant_revenue_losses;
DROP VIEW IF EXISTS view_failure_reasons_distribution;
DROP VIEW IF EXISTS view_top_merchants_revenue;

-- 1. Bank-wise Success Rates View
CREATE VIEW view_bank_success_rates AS
SELECT
    b.bank_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
FROM transactions t
JOIN banks b ON t.bank_id = b.bank_id
GROUP BY b.bank_name;

-- 2. Payment Mode-wise Failure Rates View
CREATE VIEW view_payment_mode_failure_rates AS
SELECT
    pm.payment_mode_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
JOIN payment_modes pm ON t.payment_mode_id = pm.payment_mode_id
GROUP BY pm.payment_mode_name;

-- 3. Hourly Failure Trend View
CREATE VIEW view_hourly_failure_trend AS
SELECT
    HOUR(t.transaction_timestamp) as transaction_hour,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
GROUP BY HOUR(t.transaction_timestamp);

-- 4. Merchant Category-wise Revenue Losses View
CREATE VIEW view_merchant_revenue_losses AS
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
GROUP BY m.merchant_category;

-- 5. Failure Reasons Distribution View
CREATE VIEW view_failure_reasons_distribution AS
SELECT
    fr.reason_name,
    COUNT(t.transaction_id) as failure_count
FROM transactions t
JOIN failure_reasons fr ON t.reason_id = fr.reason_id
WHERE t.transaction_status = 'Failure'
GROUP BY fr.reason_name;

-- 6. Top Merchants by Realized Revenue View
CREATE VIEW view_top_merchants_revenue AS
SELECT
    m.merchant_name,
    m.merchant_category,
    ROUND(SUM(t.transaction_amount), 2) as total_revenue
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.transaction_status = 'Success'
GROUP BY m.merchant_name, m.merchant_category;
