-- ====================================================================
-- Database Schema: finpay_analytics
-- Pine Labs Transaction Failure Prediction System
-- ====================================================================

CREATE DATABASE IF NOT EXISTS finpay_analytics;
USE finpay_analytics;

-- Drop tables in reverse dependency order to avoid foreign key checks issues
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS devices;
DROP TABLE IF EXISTS failure_reasons;
DROP TABLE IF EXISTS payment_modes;
DROP TABLE IF EXISTS banks;
DROP TABLE IF EXISTS merchants;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS city_master;

-- 1. City Master Table
CREATE TABLE city_master (
    city_id INT AUTO_INCREMENT PRIMARY KEY,
    city_name VARCHAR(100) NOT NULL UNIQUE,
    city_tier ENUM('Tier 1', 'Tier 2', 'Tier 3') NOT NULL,
    state VARCHAR(100) NOT NULL
);

-- 2. Customers Table
CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    age INT NOT NULL,
    gender ENUM('Male', 'Female', 'Other') NOT NULL,
    city_id INT NOT NULL,
    customer_since DATE NOT NULL,
    FOREIGN KEY (city_id) REFERENCES city_master(city_id) ON DELETE CASCADE
);

-- 3. Merchants Table
CREATE TABLE merchants (
    merchant_id INT AUTO_INCREMENT PRIMARY KEY,
    merchant_name VARCHAR(100) NOT NULL,
    merchant_category ENUM('Grocery', 'Electronics', 'Restaurant', 'Pharmacy', 'Fashion') NOT NULL,
    city_id INT NOT NULL,
    merchant_tenure_months INT NOT NULL,
    FOREIGN KEY (city_id) REFERENCES city_master(city_id) ON DELETE CASCADE
);

-- 4. Banks Table
CREATE TABLE banks (
    bank_id INT AUTO_INCREMENT PRIMARY KEY,
    bank_name VARCHAR(100) NOT NULL UNIQUE,
    bank_type ENUM('Public', 'Private') NOT NULL
);

-- 5. Payment Modes Table
CREATE TABLE payment_modes (
    payment_mode_id INT AUTO_INCREMENT PRIMARY KEY,
    payment_mode_name VARCHAR(50) NOT NULL UNIQUE
);

-- 6. Failure Reasons Table
CREATE TABLE failure_reasons (
    reason_id INT AUTO_INCREMENT PRIMARY KEY,
    reason_name VARCHAR(100) NOT NULL UNIQUE
);

-- 7. Devices Table (Normalized: linked to merchant)
CREATE TABLE devices (
    device_id INT AUTO_INCREMENT PRIMARY KEY,
    merchant_id INT NOT NULL,
    device_type ENUM('Android POS', 'Smart POS', 'Traditional POS') NOT NULL,
    network_strength ENUM('Good', 'Average', 'Poor') NOT NULL,
    installation_date DATE NOT NULL,
    FOREIGN KEY (merchant_id) REFERENCES merchants(merchant_id) ON DELETE CASCADE
);

-- 8. Transactions Table (Main Fact Table)
CREATE TABLE transactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    merchant_id INT NOT NULL,
    bank_id INT NOT NULL,
    payment_mode_id INT NOT NULL,
    device_id INT NOT NULL,
    reason_id INT DEFAULT NULL, -- Nullable (Null if transaction_status is 'Success')
    transaction_amount DECIMAL(10, 2) NOT NULL,
    transaction_timestamp DATETIME NOT NULL,
    transaction_status ENUM('Success', 'Failure') NOT NULL,
    previous_failed_transactions INT DEFAULT 0,
    
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE,
    FOREIGN KEY (merchant_id) REFERENCES merchants(merchant_id) ON DELETE CASCADE,
    FOREIGN KEY (bank_id) REFERENCES banks(bank_id) ON DELETE CASCADE,
    FOREIGN KEY (payment_mode_id) REFERENCES payment_modes(payment_mode_id) ON DELETE CASCADE,
    FOREIGN KEY (device_id) REFERENCES devices(device_id) ON DELETE CASCADE,
    FOREIGN KEY (reason_id) REFERENCES failure_reasons(reason_id) ON DELETE SET NULL
);

-- Performance Optimization Indexes
CREATE INDEX idx_trans_timestamp ON transactions(transaction_timestamp);
CREATE INDEX idx_trans_status ON transactions(transaction_status);
CREATE INDEX idx_trans_cust_time ON transactions(customer_id, transaction_timestamp);
CREATE INDEX idx_trans_merchant ON transactions(merchant_id);


-- ====================================================================
-- SQL Views for Power BI Integration
-- ====================================================================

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

