# SQL Analytics Report
### Pine Labs Transaction Failure Prediction System
Generated on: 2026-06-08 00:29:53

This report presents the execution results of the advanced SQL analytics queries against the MySQL database. These queries demonstrate standard analytics techniques, business impact evaluations, and window functions used in FinTech data analysis.

## 1: Bank-wise Success Rate
**Purpose**: Identify banks with highest and lowest transaction success rates

```sql
SELECT
    b.bank_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
FROM transactions t
JOIN banks b ON t.bank_id = b.bank_id
GROUP BY b.bank_name
ORDER BY success_rate DESC;
```

### Query Output:

| bank_name    | total_transactions | successful_transactions | success_rate |
| ------------ | ------------------ | ----------------------- | ------------ |
| IndusInd     | 5041               | 4558                    | 90.42        |
| Axis         | 4939               | 4464                    | 90.38        |
| PNB          | 4947               | 4470                    | 90.36        |
| BOB          | 5122               | 4624                    | 90.28        |
| Federal Bank | 4963               | 4475                    | 90.17        |
| Kotak        | 5050               | 4549                    | 90.08        |
| HDFC         | 4906               | 4418                    | 90.05        |
| Yes Bank     | 5129               | 4589                    | 89.47        |
| ICICI        | 4956               | 4423                    | 89.25        |
| SBI          | 4947               | 4412                    | 89.19        |

---

## 2: Payment Mode-wise Failure Rate
**Purpose**: Compare failure rates between UPI, Cards, Wallets, and Net Banking

```sql
SELECT
    pm.payment_mode_name,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
JOIN payment_modes pm ON t.payment_mode_id = pm.payment_mode_id
GROUP BY pm.payment_mode_name
ORDER BY failure_rate DESC;
```

### Query Output:

| payment_mode_name | total_transactions | failed_transactions | failure_rate |
| ----------------- | ------------------ | ------------------- | ------------ |
| Card              | 12511              | 1304                | 10.42        |
| Net Banking       | 12461              | 1269                | 10.18        |
| Wallet            | 12550              | 1243                | 9.90         |
| UPI               | 12478              | 1202                | 9.63         |

---

## 3: Hourly Failure Analysis
**Purpose**: Identify hourly traffic patterns and peak failure times

```sql
SELECT
    HOUR(t.transaction_timestamp) as transaction_hour,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
FROM transactions t
GROUP BY HOUR(t.transaction_timestamp)
ORDER BY transaction_hour;
```

### Query Output:

| transaction_hour | total_transactions | failed_transactions | failure_rate |
| ---------------- | ------------------ | ------------------- | ------------ |
| 0                | 2087               | 151                 | 7.24         |
| 1                | 2071               | 154                 | 7.44         |
| 2                | 2159               | 169                 | 7.83         |
| 3                | 2127               | 173                 | 8.13         |
| 4                | 2114               | 173                 | 8.18         |
| 5                | 2072               | 153                 | 7.38         |
| 6                | 2099               | 159                 | 7.58         |
| 7                | 2021               | 179                 | 8.86         |
| 8                | 2066               | 196                 | 9.49         |
| 9                | 2097               | 170                 | 8.11         |
| 10               | 2027               | 160                 | 7.89         |
| 11               | 2012               | 169                 | 8.40         |
| 12               | 2166               | 172                 | 7.94         |
| 13               | 2153               | 184                 | 8.55         |
| 14               | 2076               | 174                 | 8.38         |
| 15               | 2081               | 159                 | 7.64         |
| 16               | 2052               | 162                 | 7.89         |
| 17               | 2096               | 163                 | 7.78         |
| 18               | 2046               | 351                 | 17.16        |
| 19               | 2095               | 381                 | 18.19        |
| 20               | 2090               | 371                 | 17.75        |
| 21               | 2121               | 375                 | 17.68        |
| 22               | 2034               | 366                 | 17.99        |
| 23               | 2038               | 154                 | 7.56         |

---

## 4: Merchant Category Analysis
**Purpose**: Analyze transaction volume and success rates by industry vertical

```sql
SELECT
    m.merchant_category,
    COUNT(t.transaction_id) as total_transactions,
    SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_transactions,
    ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
FROM transactions t
JOIN merchants m ON t.merchant_id = m.merchant_id
GROUP BY m.merchant_category
ORDER BY success_rate DESC;
```

### Query Output:

| merchant_category | total_transactions | successful_transactions | success_rate |
| ----------------- | ------------------ | ----------------------- | ------------ |
| Fashion           | 9881               | 9021                    | 91.30        |
| Restaurant        | 10074              | 9186                    | 91.19        |
| Pharmacy          | 10182              | 9283                    | 91.17        |
| Grocery           | 10044              | 8999                    | 89.60        |
| Electronics       | 9819               | 8493                    | 86.50        |

---

## 5: Top 10 Merchants by Revenue
**Purpose**: Find high-value merchants contributing to the platform's volume

```sql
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
```

### Query Output:

| merchant_name        | merchant_category | total_revenue |
| -------------------- | ----------------- | ------------- |
| Sangeetha Mobiles 96 | Electronics       | 24556344.60   |
| Vijay Sales 82       | Electronics       | 24525493.89   |
| Sangeetha Mobiles 77 | Electronics       | 23364743.69   |
| Vijay Sales 83       | Electronics       | 23281975.47   |
| Vijay Sales 21       | Electronics       | 22237425.20   |
| Poorvika 30          | Electronics       | 21601241.60   |
| Poorvika 56          | Electronics       | 21425347.49   |
| Poorvika 22          | Electronics       | 21339359.56   |
| Vijay Sales 94       | Electronics       | 21048460.56   |
| Sangeetha Mobiles 59 | Electronics       | 21047548.55   |

---

## 6: Top 10 Merchants by Failure Count
**Purpose**: Identify merchants encountering the most payment failures

```sql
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
```

### Query Output:

| merchant_name  | merchant_category | failed_transaction_count |
| -------------- | ----------------- | ------------------------ |
| 1mg Store 88   | Pharmacy          | 146                      |
| Big Bazaar 92  | Grocery           | 142                      |
| Spencers 55    | Grocery           | 125                      |
| Domino's 26    | Restaurant        | 124                      |
| Croma 70       | Electronics       | 121                      |
| 1mg Store 67   | Pharmacy          | 115                      |
| Vijay Sales 61 | Electronics       | 112                      |
| Pizza Hut 33   | Restaurant        | 107                      |
| Medplus 8      | Pharmacy          | 107                      |
| Domino's 38    | Restaurant        | 104                      |

---

## 7: Business Impact: Revenue Lost Due to Failures
**Purpose**: Calculate direct financial impact of failures by merchant category

```sql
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
```

### Query Output:

| merchant_category | revenue_lost_inr | revenue_realized_inr | pct_revenue_lost |
| ----------------- | ---------------- | -------------------- | ---------------- |
| Electronics       | 67320254.65      | 413446533.01         | 14.00            |
| Fashion           | 8930427.05       | 82113639.68          | 9.81             |
| Restaurant        | 2746030.68       | 28068218.49          | 8.91             |
| Pharmacy          | 2281411.83       | 23271744.35          | 8.93             |
| Grocery           | 2143585.53       | 18190665.90          | 10.54            |

---

## 8: Running Average Transaction Amount (Window Function)
**Purpose**: Fetch a rolling average of the customer's last 5 transactions

```sql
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
```

### Query Output:

| transaction_id | customer_name | transaction_timestamp | transaction_amount | running_avg_last_5_tx |
| -------------- | ------------- | --------------------- | ------------------ | --------------------- |
| 1104           | Aarav Bhat    | 2026-05-09 15:46:39   | 1098.12            | 1098.12               |
| 3786           | Aarav Bhat    | 2026-05-11 06:37:05   | 3990.49            | 2544.31               |
| 4236           | Aarav Bhat    | 2026-05-11 13:14:15   | 2636.38            | 2575.00               |
| 4527           | Aarav Bhat    | 2026-05-11 17:18:10   | 13307.75           | 5258.19               |
| 5450           | Aarav Bhat    | 2026-05-12 06:54:17   | 3351.70            | 4876.89               |
| 5869           | Aarav Bhat    | 2026-05-12 13:29:39   | 2583.10            | 5173.88               |
| 10375          | Aarav Bhat    | 2026-05-15 05:58:01   | 17376.87           | 7851.16               |
| 10749          | Aarav Bhat    | 2026-05-15 11:24:19   | 3196.77            | 7963.24               |
| 11577          | Aarav Bhat    | 2026-05-15 22:43:50   | 2565.52            | 5814.79               |
| 12523          | Aarav Bhat    | 2026-05-16 12:05:53   | 581.55             | 5260.76               |
| 12633          | Aarav Bhat    | 2026-05-16 13:42:01   | 93698.46           | 23483.83              |
| 12903          | Aarav Bhat    | 2026-05-16 17:23:55   | 1269.63            | 20262.39              |
| 13329          | Aarav Bhat    | 2026-05-16 23:36:23   | 518.45             | 19726.72              |
| 13914          | Aarav Bhat    | 2026-05-17 08:26:01   | 92.72              | 19232.16              |
| 15023          | Aarav Bhat    | 2026-05-18 00:43:55   | 11898.72           | 21495.60              |
| 15040          | Aarav Bhat    | 2026-05-18 00:52:57   | 4301.33            | 3616.17               |
| 15812          | Aarav Bhat    | 2026-05-18 12:09:58   | 4378.63            | 4237.97               |
| 16967          | Aarav Bhat    | 2026-05-19 05:15:51   | 259.85             | 4186.25               |
| 17216          | Aarav Bhat    | 2026-05-19 09:03:27   | 1846.98            | 4537.10               |
| 19195          | Aarav Bhat    | 2026-05-20 14:29:14   | 42997.82           | 10756.92              |
| 20680          | Aarav Bhat    | 2026-05-21 11:44:52   | 10551.73           | 12007.00              |
| 21088          | Aarav Bhat    | 2026-05-21 17:31:29   | 4326.74            | 11996.62              |
| 22383          | Aarav Bhat    | 2026-05-22 12:20:42   | 5454.44            | 13035.54              |
| 26561          | Aarav Bhat    | 2026-05-25 00:39:23   | 3713.76            | 13408.90              |
| 26964          | Aarav Bhat    | 2026-05-25 06:21:56   | 81614.22           | 21132.18              |
| 27204          | Aarav Bhat    | 2026-05-25 09:49:18   | 3639.76            | 19749.78              |
| 27641          | Aarav Bhat    | 2026-05-25 16:14:59   | 13219.27           | 21528.29              |
| 29036          | Aarav Bhat    | 2026-05-26 13:35:41   | 3592.45            | 21155.89              |
| 29133          | Aarav Bhat    | 2026-05-26 14:39:55   | 4759.34            | 21365.01              |
| 30032          | Aarav Bhat    | 2026-05-27 03:51:13   | 792.60             | 5200.68               |

---

## 9: Previous Transaction Failure Detection (LAG Window Function)
**Purpose**: Check if the customer's immediate previous transaction was a failure

```sql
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
```

### Query Output:

| transaction_id | customer_name | transaction_timestamp | transaction_amount | transaction_status | previous_transaction_status |
| -------------- | ------------- | --------------------- | ------------------ | ------------------ | --------------------------- |
| 1104           | Aarav Bhat    | 2026-05-09 15:46:39   | 1098.12            | Success            | NULL                        |
| 3786           | Aarav Bhat    | 2026-05-11 06:37:05   | 3990.49            | Success            | Success                     |
| 4236           | Aarav Bhat    | 2026-05-11 13:14:15   | 2636.38            | Success            | Success                     |
| 4527           | Aarav Bhat    | 2026-05-11 17:18:10   | 13307.75           | Success            | Success                     |
| 5450           | Aarav Bhat    | 2026-05-12 06:54:17   | 3351.70            | Success            | Success                     |
| 5869           | Aarav Bhat    | 2026-05-12 13:29:39   | 2583.10            | Success            | Success                     |
| 10375          | Aarav Bhat    | 2026-05-15 05:58:01   | 17376.87           | Success            | Success                     |
| 10749          | Aarav Bhat    | 2026-05-15 11:24:19   | 3196.77            | Success            | Success                     |
| 11577          | Aarav Bhat    | 2026-05-15 22:43:50   | 2565.52            | Success            | Success                     |
| 12523          | Aarav Bhat    | 2026-05-16 12:05:53   | 581.55             | Success            | Success                     |
| 12633          | Aarav Bhat    | 2026-05-16 13:42:01   | 93698.46           | Failure            | Success                     |
| 12903          | Aarav Bhat    | 2026-05-16 17:23:55   | 1269.63            | Failure            | Failure                     |
| 13329          | Aarav Bhat    | 2026-05-16 23:36:23   | 518.45             | Success            | Failure                     |
| 13914          | Aarav Bhat    | 2026-05-17 08:26:01   | 92.72              | Success            | Success                     |
| 15023          | Aarav Bhat    | 2026-05-18 00:43:55   | 11898.72           | Success            | Success                     |
| 15040          | Aarav Bhat    | 2026-05-18 00:52:57   | 4301.33            | Success            | Success                     |
| 15812          | Aarav Bhat    | 2026-05-18 12:09:58   | 4378.63            | Success            | Success                     |
| 16967          | Aarav Bhat    | 2026-05-19 05:15:51   | 259.85             | Success            | Success                     |
| 17216          | Aarav Bhat    | 2026-05-19 09:03:27   | 1846.98            | Success            | Success                     |
| 19195          | Aarav Bhat    | 2026-05-20 14:29:14   | 42997.82           | Success            | Success                     |
| 20680          | Aarav Bhat    | 2026-05-21 11:44:52   | 10551.73           | Success            | Success                     |
| 21088          | Aarav Bhat    | 2026-05-21 17:31:29   | 4326.74            | Failure            | Success                     |
| 22383          | Aarav Bhat    | 2026-05-22 12:20:42   | 5454.44            | Success            | Failure                     |
| 26561          | Aarav Bhat    | 2026-05-25 00:39:23   | 3713.76            | Success            | Success                     |
| 26964          | Aarav Bhat    | 2026-05-25 06:21:56   | 81614.22           | Success            | Success                     |
| 27204          | Aarav Bhat    | 2026-05-25 09:49:18   | 3639.76            | Success            | Success                     |
| 27641          | Aarav Bhat    | 2026-05-25 16:14:59   | 13219.27           | Success            | Success                     |
| 29036          | Aarav Bhat    | 2026-05-26 13:35:41   | 3592.45            | Success            | Success                     |
| 29133          | Aarav Bhat    | 2026-05-26 14:39:55   | 4759.34            | Success            | Success                     |
| 30032          | Aarav Bhat    | 2026-05-27 03:51:13   | 792.60             | Success            | Success                     |

---

## 10: Top 3 Merchants Per City Tier by Revenue (DENSE_RANK)
**Purpose**: Showcase ranking inside partitions using CTEs

```sql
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
```

### Query Output:

| city_tier | revenue_rank | merchant_name        | total_revenue |
| --------- | ------------ | -------------------- | ------------- |
| Tier 1    | 1            | Vijay Sales 82       | 24525493.89   |
| Tier 1    | 2            | Sangeetha Mobiles 77 | 23364743.69   |
| Tier 1    | 3            | Vijay Sales 83       | 23281975.47   |
| Tier 2    | 1            | Sangeetha Mobiles 96 | 24556344.60   |
| Tier 2    | 2            | Poorvika 30          | 21601241.60   |
| Tier 2    | 3            | Poorvika 41          | 20444565.38   |
| Tier 3    | 1            | Vijay Sales 94       | 21048460.56   |
| Tier 3    | 2            | Vijay Sales 23       | 20112285.00   |
| Tier 3    | 3            | Vijay Sales 61       | 18018033.45   |

---
