# Finepay Analytics: Pine Labs Transaction Failure Prediction System

**ROC-AUC: 0.8642 | Accuracy: 87.33% | Transactions Simulated: 50,000 | Advanced SQL Analytics: 10 Queries**

Welcome to the **Finepay Transaction Failure Prediction System**, a production-style Data Engineering, Analytics, and Machine Learning project inspired by real-world payment processing ecosystems such as Pine Labs.

The objective of this project is to identify, analyze, and predict payment transaction failures before they impact merchants and customers. To achieve this, a fully normalized MySQL database was designed and populated with **50,000 realistic fintech transactions** generated using domain-driven business rules that simulate network issues, gateway congestion, high-value transaction risks, and customer retry behavior.
The project combines **Data Engineering, Advanced SQL Analytics, Business Intelligence, and Machine Learning** into a single end-to-end pipeline. It includes a normalized 3NF database schema, automated transaction simulation engine, KPI dashboard generation, business-focused visualizations, interview-ready SQL analytics, and a Random Forest prediction model capable of proactively identifying high-risk transactions.

By transforming raw transaction data into actionable insights, the system demonstrates how fintech organizations can reduce transaction failures, recover lost revenue, improve merchant experience, and enable data-driven operational decision-making.

---

## Project Architecture & Data Flow

The Finepay Analytics platform follows a complete end-to-end fintech analytics pipeline, starting from transaction generation and ending with real-time failure prediction and business intelligence reporting.

```mermaid
graph TD

    A[Schema Creation] --> B[Master Data Seeding]
    B --> C[Transaction Simulation Engine]
    C --> D[(MySQL Database)]

    D --> E[SQL Analytics Engine]
    D --> F[Dashboard KPI Generator]
    D --> G[Visualization Pipeline]
    D --> H[Machine Learning Pipeline]

    H --> I[Feature Engineering]
    I --> J[Random Forest Model]
    J --> K[Transaction Failure Prediction CLI]

    E --> L[EDA Report]
    F --> M[Dashboard Metrics JSON]
    G --> N[Business Insight Charts]
```

### System Workflow

#### Phase 1: Data Engineering Layer

* A normalized MySQL database schema (3NF) is created.
* Master data entities such as customers, merchants, banks, payment modes, failure reasons, cities, and POS devices are populated.
* A transaction simulation engine generates 50,000 realistic payment transactions using domain-specific business rules.

#### Phase 2: Analytics Layer

* Advanced SQL analytics queries are executed to analyze transaction success rates, failure patterns, revenue loss, merchant performance, and operational bottlenecks.
* Results are automatically compiled into a structured analytics report.

#### Phase 3: Business Intelligence Layer

* KPI dashboards are generated directly from transactional data.
* Visualization scripts create business-focused charts highlighting transaction failures, bank performance, payment mode reliability, and revenue impact.

#### Phase 4: Machine Learning Layer

* Transaction records are transformed through feature engineering.
* A Random Forest classifier is trained to predict transaction failures before they occur.
* Feature importance analysis identifies the strongest operational risk factors.

#### Phase 5: Prediction Layer

* The trained model is deployed through a prediction CLI tool.
* New transaction inputs can be evaluated in real time to estimate failure probability and proactively flag high-risk transactions.

```
```

```

### Data Generation & Processing Workflow

The transaction dataset is built through a multi-stage pipeline that mirrors how data is created, stored, and analyzed in a real-world fintech environment.

#### Step 1: Database Schema Initialization

**File:** `sql/schema.sql`

A normalized MySQL schema (3NF) is created to establish the foundational data model. This step defines all tables, primary keys, foreign keys, constraints, and performance indexes required for transaction analytics and machine learning.

#### Step 2: Master Data Population

**Files:** `sql/seed_master_data.sql`, `scripts/seed_master_data.py`

Reference entities are populated into the database, including:

* Cities and City Tiers
* Customers
* Merchants
* Banks
* Payment Modes
* Failure Reasons
* POS Devices

These entities serve as the operational foundation for transaction simulation and downstream analytics.

#### Step 3: Transaction Simulation Engine

**File:** `scripts/generate_transactions.py`

A domain-driven transaction simulator generates **50,000 realistic payment transactions** and inserts them directly into MySQL.

The simulator applies real-world fintech business rules such as:

* POS network quality impact
* Peak-hour gateway congestion
* High-value transaction risk
* Customer retry behavior
* Fraud and security lockout scenarios

This creates a chronologically consistent transaction history suitable for analytics, dashboarding, and machine learning model training.

#### Step 4: Analytics & Machine Learning Readiness

Once the transactional dataset is generated:

* SQL analytics queries are executed to extract business insights.
* KPI dashboards and visualizations are generated automatically.
* Machine learning features are engineered from transaction history.
* The prediction model is trained to identify high-risk transactions before failure occurs.

---

## Database Schema (3NF)

The project is built on a **normalized MySQL database (Third Normal Form - 3NF)** designed to eliminate redundancy, maintain data integrity, and support efficient analytics and machine learning workflows.

The database, **`finpay_analytics`**, consists of eight interconnected tables that collectively model a real-world payment processing ecosystem.

### 1. `city_master`

Serves as the geographical reference table containing city and city-tier information.

**Purpose:**

* Customer segmentation by region
* Merchant location analysis
* Tier-wise business performance reporting

---

### 2. `customers`

Stores customer demographic and onboarding information.

**Key Attributes:**

* Customer Name
* Age
* Gender
* City
* Customer Since Date

**Purpose:**

* Customer behavior analysis
* Demographic segmentation
* Feature generation for machine learning

---

### 3. `merchants`

Maintains information about merchants operating on the platform.

**Key Attributes:**

* Merchant Name
* Merchant Category
* City
* Merchant Tenure

**Purpose:**

* Merchant performance tracking
* Revenue analysis
* Merchant risk assessment

---

### 4. `banks`

Stores banking partners involved in transaction processing.

**Key Attributes:**

* Bank Name
* Bank Type (Public / Private)

**Purpose:**

* Bank-wise success rate analysis
* Gateway performance monitoring
* Reliability benchmarking

---

### 5. `payment_modes`

Defines the payment methods available within the ecosystem.

**Supported Modes:**

* UPI
* Cards
* Wallets
* Net Banking

**Purpose:**

* Payment method performance analysis
* Failure pattern identification
* Customer payment preference analysis

---

### 6. `failure_reasons`

Contains a normalized catalog of transaction failure causes.

**Examples:**

* Timeout
* Network Error
* Fraud Block
* Wrong PIN
* Insufficient Balance

**Purpose:**

* Root-cause analysis
* Operational monitoring
* Business impact assessment

---

### 7. `devices`

Represents POS devices deployed at merchant locations.

**Key Attributes:**

* Device Type
* Network Strength
* Installation Date

**Purpose:**

* Infrastructure monitoring
* Network reliability analysis
* Device-level failure tracking

---

### 8. `transactions` (Fact Table)

The central fact table containing all transaction records and relationships to customers, merchants, banks, payment modes, devices, and failure reasons.

**Key Attributes:**

* Transaction Amount
* Transaction Timestamp
* Transaction Status
* Previous Failed Transactions

**Purpose:**

* Transaction analytics
* KPI generation
* Revenue impact analysis
* Machine learning model training
* Transaction failure prediction

---

### Schema Design Highlights

* Fully normalized relational design (3NF)
* Strong referential integrity through foreign keys
* Indexed transaction tables for analytical performance
* Supports advanced SQL analytics, dashboarding, and machine learning pipelines
* Designed to simulate a production-grade fintech transaction ecosystem


---

## Transaction Failure Simulation Rules

To create a realistic fintech transaction ecosystem, the transaction generation engine applies a set of domain-driven business rules inspired by common operational challenges observed in digital payment networks. These rules introduce controlled failure patterns that mimic real-world transaction behavior and provide meaningful signals for analytics and machine learning.

### Rule 1: Poor Network Connectivity

Transactions processed through POS devices with **Poor** network strength experience a significantly higher probability of failure (**45%**).

**Primary Failure Reasons:**

* Network Error
* Timeout

**Business Rationale:**
Unstable network connectivity is one of the leading causes of transaction disruptions in distributed payment infrastructures.

---

### Rule 2: Average Network Connectivity

Transactions originating from devices with **Average** network strength are assigned a moderate baseline failure probability (**3%**).

**Business Rationale:**
Even reasonably stable networks may occasionally experience latency, packet loss, or temporary service degradation.

---

### Rule 3: Good Network Connectivity

Transactions processed through devices with **Good** network strength operate with a minimal baseline failure probability (**0.5%**).

**Business Rationale:**
Well-maintained network infrastructure significantly improves transaction reliability and customer experience.

---

### Rule 4: Peak-Hour Gateway Congestion

Transactions occurring during peak traffic periods (**18:00–22:00**) receive an additional **10%** failure probability.

**Primary Failure Reasons:**

* Bank Server Down
* Timeout

**Business Rationale:**
High transaction volumes can overload banking gateways and payment processing systems, resulting in increased transaction latency and failure rates.

---

### Rule 5: High-Value Transaction Risk

Transactions exceeding **₹10,000** are assigned an additional **5%** failure probability.

**Primary Failure Reasons:**

* Insufficient Balance
* Fraud Block

**Business Rationale:**
Higher-value transactions typically undergo stricter validation and fraud monitoring, increasing the likelihood of transaction rejection.

---

### Rule 6: Repeated Failure Lockout

Customers with more than **three consecutive failed transactions** receive an additional **50%** failure probability on subsequent attempts.

**Business Rationale:**
Repeated transaction failures often trigger security controls, fraud prevention systems, account restrictions, or temporary lockout mechanisms.

---

### Simulation Objective

These rules collectively generate realistic transaction failure patterns that enable:

* Advanced SQL analytics and root-cause analysis
* Business intelligence and operational reporting
* Revenue loss estimation
* Merchant and bank performance monitoring
* Machine learning-based transaction failure prediction

The resulting dataset closely resembles a real-world fintech transaction environment, making it suitable for both analytical exploration and predictive modeling.


---

## Executive Dashboard KPI Summary

To evaluate the overall health and performance of the simulated payment ecosystem, a dashboard analytics layer was built on top of the transaction database. The dashboard aggregates operational, financial, and reliability metrics directly from the 50,000 generated transactions and provides a high-level view of platform performance.

### Key Performance Indicators (KPIs)

| Metric                       |           Value |
| ---------------------------- | --------------: |
| Total Transactions Processed |          50,000 |
| System Success Rate          |          89.96% |
| System Failure Rate          |          10.04% |
| Revenue Successfully Settled | ₹565,090,801.43 |
| Revenue Lost to Failures     |  ₹83,421,709.74 |
| Revenue Loss Rate            |          12.86% |

### Business Interpretation

* The platform successfully processed **89.96%** of all transaction attempts, demonstrating overall system reliability under simulated real-world conditions.
* Approximately **10.04%** of transactions failed due to operational factors such as poor network connectivity, gateway congestion, high-risk transactions, and customer lockout scenarios.
* More than **₹565 million** in transaction value was successfully settled through the payment ecosystem.
* Failed transactions resulted in approximately **₹83.4 million** in unrealized revenue, highlighting the direct financial impact of transaction reliability issues.
* The calculated **12.86% revenue loss rate** demonstrates why proactive transaction monitoring and failure prediction are critical for fintech platforms.

### Dashboard Outputs

The dashboard layer automatically generates:

* Executive KPI summaries
* Bank-wise performance metrics
* Payment mode reliability analysis
* Revenue loss breakdowns
* Hourly transaction failure trends
* Merchant category performance insights

All dashboard metrics are exported in JSON format through:

```text
reports/dashboard_metrics.json
```

This structured output can be integrated into business intelligence platforms such as Power BI, Tableau, Streamlit, or internal monitoring dashboards for real-time operational reporting.

## Machine Learning & Predictive Analytics

The final stage of the pipeline focuses on proactively identifying high-risk transactions before failure occurs. A supervised machine learning model was trained using historical transaction data to predict the probability of transaction failure and support real-time operational decision-making.

The training pipeline is implemented in:

```text
scripts/train_model.py
```

### Prediction Objective

The model predicts the transaction outcome:

| Target Value | Meaning |
| ------------ | ------- |
| 0            | Success |
| 1            | Failure |

This transforms transaction monitoring from a reactive process into a predictive risk management system capable of flagging problematic transactions before they impact customers and merchants.

---

### Feature Engineering

To improve predictive performance, several domain-driven features were engineered from the raw transaction data.

#### Operational Risk Features

* **network_risk_score** – Numerical representation of POS network quality.
* **is_peak_hour** – Identifies transactions occurring during high-traffic periods (18:00–22:00).
* **is_high_value_transaction** – Flags transactions exceeding ₹10,000.

#### Customer Behavior Features

* **customer_failure_history** – Tracks recent transaction failure patterns.
* **is_repeated_failures** – Indicates whether a customer has experienced more than three consecutive failures.

#### Merchant Intelligence Features

* **merchant_failure_rate** – Historical merchant-level failure probability calculated using Laplace-smoothed target encoding.

These engineered features allow the model to capture operational bottlenecks, customer behavior patterns, and merchant-level risk signals.

---

### Model Selection

A **Random Forest Classifier** was selected because it:

* Handles mixed numerical and categorical features effectively.
* Captures non-linear relationships between variables.
* Is robust to noisy data.
* Provides interpretable feature importance rankings.
* Performs well on tabular business datasets.

The model was trained using class balancing techniques to address transaction outcome imbalance and improve failure detection performance.

---

### Model Performance

The trained model successfully learned the simulated transaction failure patterns and exceeded the project performance target.

| Metric        |  Score |
| ------------- | -----: |
| ROC-AUC Score | 0.8642 |
| Test Accuracy | 87.33% |

#### Confusion Matrix

| Actual / Predicted | Success | Failure |
| ------------------ | ------: | ------: |
| Success            |    8090 |     906 |
| Failure            |     361 |     643 |

### Performance Interpretation

* The model achieves a **ROC-AUC of 0.8642**, indicating strong separation between successful and failed transactions.
* The classifier correctly identifies a significant portion of high-risk transactions while maintaining overall system accuracy.
* The relatively low number of false negatives demonstrates the model's ability to capture operational risk events before they occur.

---

### Feature Importance Analysis

Feature importance analysis revealed that operational infrastructure factors were the strongest predictors of transaction failure.

#### Top Predictive Features

1. Poor Network Strength
2. Network Risk Score
3. Good Network Strength
4. Merchant Failure Rate
5. Transaction Hour
6. Peak Hour Indicator
7. Transaction Amount

**Key Insight:**

Poor POS network connectivity emerged as the most influential predictor of transaction failure, validating the domain-driven business rules implemented within the transaction simulation engine.

The feature importance visualization is generated automatically and stored at:

```text
plots/feature_importance.png
```

Detailed model evaluation metrics are available in:

```text
reports/model_report.md
```

---

## Project Setup & Execution

The project can be executed end-to-end through a simple multi-stage workflow, beginning with database initialization and ending with real-time transaction failure prediction.

### Prerequisites

* Python 3.8+
* MySQL Server 8.0+
* Required Python libraries

Install dependencies:

```bash
pip install mysql-connector-python pandas scikit-learn matplotlib joblib tabulate
```

---

### Step 1: Configure Database Connection

Update the `.env` file with your MySQL credentials:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=finpay_analytics
```

---

### Step 2: Create Database Schema

```bash
python scripts/db_client.py -f sql/schema.sql
```

Creates all normalized database tables, constraints, and indexes.

---

### Step 3: Populate Master Data

```bash
python scripts/seed_master_data.py
```

Seeds cities, customers, merchants, banks, payment modes, failure reasons, and POS devices.

---

### Step 4: Generate Transaction Dataset

```bash
python scripts/generate_transactions.py
```

Generates and inserts 50,000 realistic fintech transactions directly into MySQL.

---

### Step 5: Run SQL Analytics

```bash
python scripts/run_analytics.py
```

Produces:

```text
reports/eda_report.md
```

containing business insights, KPI calculations, and advanced SQL query outputs.

---

### Step 6: Train the Machine Learning Model

```bash
python scripts/train_model.py
```

Outputs:

* Trained model file
* Feature importance chart
* Performance metrics
* Model evaluation report

---

### Step 7: Generate Business Dashboards & Visualizations

```bash
python scripts/generate_plots.py
```

Creates business intelligence visualizations in:

```text
plots/
```

including transaction trends, bank performance, revenue impact analysis, and failure distributions.

---

### Step 8: Run Real-Time Failure Predictions

Example prediction request:

```bash
python scripts/predict.py --amount 15000 --bank SBI --payment_mode UPI --network_strength Poor --merchant_category Electronics --hour 20 --city_tier "Tier 1" --previous_failed_transactions 4 --merchant_id 5
```

Interactive mode:

```bash
python scripts/predict.py
```

The model returns a transaction failure probability score, enabling proactive identification of high-risk payment events before transaction completion.

---

## 📊 Power BI Dashboard Integration

The Finepay Analytics project includes built-in database views optimized for direct Power BI integration. This setup mirrors production environments where BI dashboards consume pre-aggregated business metrics instead of performing heavy transformations on raw transactional tables.

### Step-by-Step Connection Setup

1. **Install Power BI Desktop**: Download and install Power BI Desktop.
2. **Install MySQL Connector**: Install MySQL Connector/NET on your system so Power BI can establish a link with MySQL.
3. **Connect to Database**: Open Power BI Desktop, select `Get Data` -> `MySQL Database`.
4. **Configure Database Settings**:
   - **Server**: `localhost`
   - **Database**: `finpay_analytics`
5. **Import Pre-aggregated SQL Views**: Rather than importing raw fact/dimension tables, import these ready-made database views:
   - `view_bank_success_rates`
   - `view_payment_mode_failure_rates`
   - `view_hourly_failure_trend`
   - `view_merchant_revenue_losses`
   - `view_failure_reasons_distribution`
   - `view_top_merchants_revenue`

### Recommended Dashboard Layout

#### Page 1: Executive Overview
* **KPI Cards**: Total Transactions, Success Rate, Failure Rate, Revenue Settled, Revenue Lost.
* **Pie/Donut Chart**: Transaction Outcome Distribution (Success vs. Failure).
* **Line Chart**: Hourly Failure Trend (Hour vs. Failure Rate).

#### Page 2: Merchant Analytics
* **Grouped Bar Chart**: Revenue Realized vs. Revenue Lost by Merchant Category.
* **Horizontal Bar Chart**: Top 10 Merchants by Realized Revenue.

#### Page 3: Banking & Payment Analytics
* **Bar Chart**: Bank Success Rate (tracking underperforming bank gateways).
* **Bar Chart**: Payment Mode Failure Rate (UPI vs Cards vs Wallets).
* **Horizontal Bar Chart**: Failure Reasons Distribution (tallying counts for Network Error, Timeout, Insufficient Balance, etc.).

#### Page 4: Predictive Machine Learning Insights
* **Feature Importance**: Import the pre-generated [plots/feature_importance.png](file:///d:/Finepay_analytics/plots/feature_importance.png) image.
* **KPI Cards**: Model evaluation metrics (ROC-AUC Score: `0.8642`, Accuracy: `87.33%`).
* **Operational Risk Highlights**: Display key model decision drivers: Poor Network (45% failure rate), Peak Hour Traffic (+10%), High Value Transaction (+5%), Repeated Customer Failures (+50%).

---

## 💬 Interview Talking Points

If asked during an interview how transaction analytics and predictions are delivered to business users:
> *"I built an end-to-end data pipeline where transactions are stored in MySQL, analyzed using advanced SQL queries, and visualised through Power BI dashboards using pre-aggregated database views. This separates analytical loads from transactional ones, reducing DAX complexity and improving performance. In parallel, a Random Forest model uses these exact features to predict failures in real time via our inference engine."*

