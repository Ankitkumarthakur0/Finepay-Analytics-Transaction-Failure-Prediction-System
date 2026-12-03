# Finepay Analytics

### Payment Transaction Failure Prediction & Business Intelligence System

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-orange?style=flat-square&logo=mysql)
![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-green?style=flat-square)
![Power BI](https://img.shields.io/badge/Business%20Intelligence-Power%20BI-yellow?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-50%2C000%20Transactions-blue?style=flat-square)
![ROC AUC](https://img.shields.io/badge/ROC--AUC-0.8642-success?style=flat-square)
![Accuracy](https://img.shields.io/badge/Accuracy-87.33%25-blue?style=flat-square)
![SQL Analytics](https://img.shields.io/badge/SQL%20Analytics-10%20Queries-orange?style=flat-square)

An end-to-end **Data Engineering, Advanced SQL Analytics, Business Intelligence, and Machine Learning** project inspired by modern payment processing ecosystems such as Pine Labs.

Finepay Analytics is designed to simulate, analyze, and predict payment transaction failures using domain-driven business rules, a normalized relational database, advanced analytical queries, and supervised machine learning.

The platform processes **50,000 synthetic fintech transactions** to identify operational bottlenecks, evaluate payment reliability, measure financial exposure, and estimate transaction failure probability.

> **Disclaimer:** This is an independent educational and portfolio project inspired by real-world fintech payment ecosystems. It is not affiliated with Pine Labs and does not use actual customer or financial transaction data.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Proposed Solution](#proposed-solution)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Data Engineering Pipeline](#data-engineering-pipeline)
- [Database Design](#database-design)
- [Transaction Failure Simulation](#transaction-failure-simulation)
- [Business Intelligence and Analytics](#business-intelligence-and-analytics)
- [Machine Learning and Predictive Analytics](#machine-learning-and-predictive-analytics)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Transaction Failure Prediction](#transaction-failure-prediction)
- [Power BI Integration](#power-bi-integration)
- [Limitations](#limitations)
- [Future Roadmap](#future-roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Project Overview

Digital payment platforms process large volumes of financial transactions across multiple banks, merchants, payment methods, and geographical regions.

Transaction failures can negatively impact customer experience, merchant operations, payment collection, and overall platform reliability.

Finepay Analytics demonstrates how an integrated data engineering and machine learning pipeline can transform raw transaction records into meaningful business insights and predictive risk scores.

### Project Highlights

| Component | Details |
| :--- | :--- |
| Total Transactions | 50,000 |
| Database Architecture | Third Normal Form (3NF) |
| Database Tables | 8 |
| Advanced SQL Queries | 10 |
| Machine Learning Algorithm | Random Forest Classifier |
| ROC-AUC Score | 0.8642 |
| Model Accuracy | 87.33% |
| Business Intelligence | Power BI |
| Prediction Interface | Command Line Interface (CLI) |
| Dataset Type | Synthetic Fintech Transactions |

---

## Problem Statement

Modern payment processing systems face several operational challenges:

- Payment failures caused by unstable network connectivity.
- Banking gateway congestion during peak transaction hours.
- High-value transaction rejection.
- Repeated customer transaction failures.
- Limited visibility into merchant-level transaction performance.
- Financial exposure associated with unsuccessful payments.
- Reactive monitoring instead of proactive risk identification.
- Difficulty identifying the underlying causes of transaction failures.

Traditional reporting systems primarily analyze failures after they occur.

This project explores a predictive approach that identifies high-risk transaction patterns before the transaction outcome is known.

---

## Proposed Solution

Finepay Analytics combines multiple technical layers into a unified analytics and prediction pipeline.

The proposed system:

1. Creates a normalized relational database representing a fintech payment ecosystem.
2. Generates synthetic transaction data using domain-driven simulation rules.
3. Performs advanced SQL analytics to identify operational and financial patterns.
4. Generates executive-level business intelligence metrics.
5. Engineers predictive features from transaction information.
6. Trains a Random Forest classification model.
7. Estimates transaction failure probability through a prediction CLI.
8. Supports business intelligence reporting through Power BI integration.

The objective is to demonstrate how payment platforms can use data-driven insights to improve operational decision-making and transaction reliability.

---

## Key Features

### Data Engineering

- Normalized MySQL database architecture.
- Automated master data population.
- Domain-driven transaction simulation.
- Generation of 50,000 synthetic payment transactions.
- Relational integrity through primary and foreign keys.
- Database indexes for analytical workloads.

### Advanced SQL Analytics

- Transaction success and failure analysis.
- Bank-wise performance monitoring.
- Payment method reliability analysis.
- Merchant performance evaluation.
- Hourly transaction failure trends.
- Failed transaction value analysis.
- Transaction failure root-cause analysis.

### Business Intelligence

- Executive KPI generation.
- Automated analytical reports.
- JSON-based dashboard metrics.
- Business-focused visualizations.
- Pre-aggregated SQL views.
- Power BI dashboard integration.

### Machine Learning

- Binary transaction outcome classification.
- Domain-driven feature engineering.
- Random Forest classification.
- Class imbalance handling.
- Feature importance analysis.
- Model performance evaluation.
- Transaction failure probability estimation.

---

## Technology Stack

| Category | Technology |
| :--- | :--- |
| Programming Language | Python |
| Relational Database | MySQL |
| Database Connectivity | MySQL Connector/Python |
| Data Processing | Pandas |
| Query Language | SQL |
| Machine Learning | Scikit-learn |
| Classification Algorithm | Random Forest |
| Data Visualization | Matplotlib |
| Model Serialization | Joblib |
| Analytical Reporting | Tabulate |
| Business Intelligence | Microsoft Power BI |
| Prediction Interface | Python CLI |
| Configuration | Environment Variables |

---

## System Architecture

The project follows a modular architecture that separates data generation, database management, analytical processing, business intelligence, and machine learning.

```mermaid
flowchart TD

    A[Database Schema Initialization] --> B[Master Data Seeding]

    B --> C[Transaction Simulation Engine]

    C --> D[(MySQL Database)]

    D --> E[Advanced SQL Analytics]
    D --> F[Dashboard KPI Generator]
    D --> G[Visualization Pipeline]
    D --> H[Machine Learning Pipeline]
    D --> O[Pre-aggregated SQL Views]

    E --> I[Exploratory Data Analysis Report]

    F --> J[Dashboard Metrics JSON]

    G --> K[Business Intelligence Charts]

    H --> L[Feature Engineering]

    L --> M[Random Forest Classifier]

    M --> N[Model Evaluation]

    M --> P[Transaction Failure Prediction CLI]

    O --> Q[Power BI Dashboard]
```

### Architecture Layers

| Layer | Responsibility |
| :--- | :--- |
| Data Engineering Layer | Database initialization, master data generation, and transaction simulation |
| Database Layer | Structured transaction storage and relational data management |
| Analytics Layer | SQL-based operational and financial analysis |
| Business Intelligence Layer | KPI generation, visualization, and reporting |
| Machine Learning Layer | Feature engineering, model training, and evaluation |
| Prediction Layer | On-demand transaction failure probability estimation |

---

## Data Engineering Pipeline

The data engineering pipeline simulates how payment transaction information can be generated, stored, processed, and analyzed within a fintech environment.

### Phase 1: Database Schema Initialization

**Source File:**

```text
sql/schema.sql
```

The database schema establishes the foundational relational structure of the project.

It defines:

- Database tables.
- Primary keys.
- Foreign keys.
- Data constraints.
- Entity relationships.
- Analytical indexes.

The schema is designed around Third Normal Form (3NF) to reduce redundancy and maintain data integrity.

### Phase 2: Master Data Population

**Source Files:**

```text
sql/seed_master_data.sql
scripts/seed_master_data.py
```

The master data population process initializes the reference entities required for transaction simulation.

These entities include:

- Cities and city tiers.
- Customers.
- Merchants.
- Banks.
- Payment modes.
- Failure reasons.
- POS devices.

### Phase 3: Transaction Simulation

**Source File:**

```text
scripts/generate_transactions.py
```

The transaction simulation engine generates 50,000 synthetic payment transactions and inserts them into the MySQL database.

The simulation incorporates:

- POS network quality.
- Banking gateway congestion.
- Transaction amount.
- Customer transaction history.
- Repeated payment failures.
- Fraud and security-related scenarios.

### Phase 4: Analytical Processing

**Source File:**

```text
scripts/run_analytics.py
```

Advanced SQL queries are executed against the generated transaction dataset to identify business and operational patterns.

### Phase 5: Machine Learning Processing

**Source File:**

```text
scripts/train_model.py
```

Transaction information is transformed into predictive features and used to train the Random Forest classification model.

---

## Database Design

### Database Name

```text
finpay_analytics
```

The project uses a normalized relational database designed around **Third Normal Form (3NF)**.

The database contains eight interconnected tables representing different components of a payment processing ecosystem.

### Database Entity Relationship Diagram

```mermaid
erDiagram

    CITY_MASTER ||--o{ CUSTOMERS : contains

    CITY_MASTER ||--o{ MERCHANTS : contains

    CUSTOMERS ||--o{ TRANSACTIONS : initiates

    MERCHANTS ||--o{ TRANSACTIONS : receives

    BANKS ||--o{ TRANSACTIONS : processes

    PAYMENT_MODES ||--o{ TRANSACTIONS : supports

    DEVICES ||--o{ TRANSACTIONS : handles

    FAILURE_REASONS o|--o{ TRANSACTIONS : explains
```

### Database Tables

| Table | Description |
| :--- | :--- |
| `city_master` | Geographical reference information and city classification |
| `customers` | Customer demographics and onboarding information |
| `merchants` | Merchant information and business categories |
| `banks` | Banking partner information |
| `payment_modes` | Supported payment methods |
| `failure_reasons` | Normalized transaction failure categories |
| `devices` | POS device and network information |
| `transactions` | Central transaction fact table |

### 1. City Master

**Table:** `city_master`

Stores geographical reference information.

**Business Applications:**

- Regional customer segmentation.
- Merchant location analysis.
- City-tier performance reporting.

### 2. Customers

**Table:** `customers`

Stores customer demographic and onboarding information.

**Key Attributes:**

- Customer name.
- Age.
- Gender.
- City.
- Customer onboarding date.

**Business Applications:**

- Customer behavior analysis.
- Demographic segmentation.
- Historical transaction risk analysis.

### 3. Merchants

**Table:** `merchants`

Stores information about merchants operating within the simulated payment ecosystem.

**Key Attributes:**

- Merchant name.
- Merchant category.
- City.
- Merchant tenure.

**Business Applications:**

- Merchant performance monitoring.
- Transaction value analysis.
- Merchant-level risk assessment.

### 4. Banks

**Table:** `banks`

Stores banking partner information.

**Key Attributes:**

- Bank name.
- Bank type.

**Business Applications:**

- Bank-wise transaction success analysis.
- Banking gateway reliability monitoring.
- Performance benchmarking.

### 5. Payment Modes

**Table:** `payment_modes`

Defines the supported payment methods.

**Supported Payment Methods:**

- UPI.
- Cards.
- Wallets.
- Net Banking.

**Business Applications:**

- Payment method reliability analysis.
- Customer payment preference analysis.
- Payment failure pattern identification.

### 6. Failure Reasons

**Table:** `failure_reasons`

Maintains a normalized catalog of transaction failure causes.

**Example Failure Reasons:**

- Network Error.
- Timeout.
- Bank Server Down.
- Fraud Block.
- Wrong PIN.
- Insufficient Balance.

**Business Applications:**

- Root-cause analysis.
- Operational monitoring.
- Failure distribution reporting.

### 7. Devices

**Table:** `devices`

Stores information about POS devices.

**Key Attributes:**

- Device type.
- Network strength.
- Installation date.

**Business Applications:**

- Infrastructure monitoring.
- Network reliability analysis.
- Device-level transaction failure tracking.

### 8. Transactions

**Table:** `transactions`

The central fact table containing transaction records and relationships with the supporting reference entities.

**Key Attributes:**

- Transaction amount.
- Transaction timestamp.
- Transaction status.
- Previous failed transactions.

**Business Applications:**

- Transaction performance analytics.
- Business KPI generation.
- Financial exposure analysis.
- Machine learning model training.
- Transaction failure prediction.

### Database Design Highlights

- Third Normal Form (3NF).
- Reduced data redundancy.
- Referential integrity.
- Structured entity relationships.
- Indexed analytical workloads.
- Support for SQL analytics and business intelligence.
- Support for machine learning feature generation.

---

## Transaction Failure Simulation

The transaction simulation engine applies domain-inspired business rules to introduce controlled operational risk patterns into the synthetic dataset.

### Simulation Rules

| Rule | Risk Condition | Failure Probability |
| :--- | :--- | ---: |
| Rule 1 | Poor Network Connectivity | 45% Baseline |
| Rule 2 | Average Network Connectivity | 3% Baseline |
| Rule 3 | Good Network Connectivity | 0.5% Baseline |
| Rule 4 | Peak Hours (18:00–22:00) | Additional 10% |
| Rule 5 | Transaction Amount Above ₹10,000 | Additional 5% |
| Rule 6 | More Than 3 Consecutive Failures | Additional 50% |

### Rule 1: Poor Network Connectivity

Transactions processed through POS devices with poor network strength are assigned a baseline failure probability of **45%**.

**Associated Failure Reasons:**

- Network Error.
- Timeout.

**Business Rationale:**

Unstable network connectivity can increase communication failures between payment terminals, banking gateways, and payment processing systems.

### Rule 2: Average Network Connectivity

Transactions originating from devices with average network strength are assigned a baseline failure probability of **3%**.

**Business Rationale:**

Moderately stable networks may experience intermittent latency, packet loss, and temporary service degradation.

### Rule 3: Good Network Connectivity

Transactions processed through devices with good network strength are assigned a baseline failure probability of **0.5%**.

**Business Rationale:**

Reliable network infrastructure reduces the likelihood of connectivity-related transaction failures.

### Rule 4: Peak-Hour Gateway Congestion

Transactions occurring between **18:00 and 22:00** receive an additional **10%** failure probability.

**Associated Failure Reasons:**

- Bank Server Down.
- Timeout.

**Business Rationale:**

Higher transaction volumes may increase the processing load on banking gateways and payment infrastructure.

### Rule 5: High-Value Transaction Risk

Transactions exceeding **₹10,000** receive an additional **5%** failure probability.

**Associated Failure Reasons:**

- Insufficient Balance.
- Fraud Block.

**Business Rationale:**

High-value transactions may require additional security validation and financial authorization.

### Rule 6: Repeated Customer Failures

Customers with more than three consecutive failed transactions receive an additional **50%** failure probability.

**Business Rationale:**

Repeated failures may trigger simulated fraud prevention mechanisms, temporary restrictions, or security lockout scenarios.

> All probabilities defined above are synthetic simulation parameters. They do not represent measured failure rates from Pine Labs or any actual payment processing organization.

---

## Business Intelligence and Analytics

The analytics layer converts transactional information into measurable operational and financial insights.

### Executive Dashboard KPI Summary

| Key Performance Indicator | Value |
| :--- | ---: |
| Total Transactions | 50,000 |
| Successful Transactions | 44,980 |
| Failed Transactions | 5,020 |
| Transaction Success Rate | 89.96% |
| Transaction Failure Rate | 10.04% |
| Successful Transaction Value | ₹565,090,801.43 |
| Failed Transaction Value | ₹83,421,709.74 |
| Failed Transaction Value Share | 12.86% |

### Transaction Outcome Distribution

```mermaid
pie showData
    title Transaction Outcome Distribution
    "Successful Transactions" : 44980
    "Failed Transactions" : 5020
```

### Business Interpretation

- The simulated payment ecosystem successfully processes 89.96% of transaction attempts.
- Approximately 10.04% of transaction attempts result in failure.
- Successful transaction value exceeds ₹565 million.
- Failed transaction attempts represent approximately ₹83.4 million in payment volume.
- Failed transactions account for 12.86% of the total attempted transaction value.

These findings demonstrate the importance of payment reliability, operational monitoring, and proactive transaction risk analysis.

> Failed transaction value represents the value associated with unsuccessful payment attempts. It should not be interpreted as confirmed permanent revenue loss because customers may retry transactions or use alternative payment methods.

### Advanced SQL Analytics

The project includes 10 advanced SQL analytical queries designed to extract business insights from transactional information.

The analytical coverage includes:

- Transaction success and failure performance.
- Bank-wise transaction reliability.
- Payment mode failure rates.
- Hourly transaction failure trends.
- Merchant category performance.
- Failed transaction value analysis.
- Transaction failure reason distribution.
- Merchant transaction value rankings.

### Analytical Outputs

| Output | File Location |
| :--- | :--- |
| Exploratory Data Analysis Report | `reports/eda_report.md` |
| Dashboard KPI Metrics | `reports/dashboard_metrics.json` |
| Model Evaluation Report | `reports/model_report.md` |
| Feature Importance Chart | `plots/feature_importance.png` |
| Business Intelligence Visualizations | `plots/` |

---

## Machine Learning and Predictive Analytics

The machine learning layer focuses on estimating the probability of payment transaction failure using supervised classification.

### Prediction Objective

The model performs binary classification.

| Target Value | Transaction Outcome |
| :---: | :--- |
| `0` | Successful Transaction |
| `1` | Failed Transaction |

The objective is to identify potentially high-risk transactions using operational, customer, merchant, and transaction-level information.

### Machine Learning Workflow

```mermaid
flowchart TD

    A[(Historical Transaction Data)] --> B[Data Preprocessing]

    B --> C[Feature Engineering]

    C --> D[Training and Evaluation Data]

    D --> E[Random Forest Classifier]

    E --> F[Model Evaluation]

    F --> G[ROC-AUC Score]

    F --> H[Confusion Matrix]

    F --> I[Feature Importance]

    E --> J[Trained Model]

    J --> K[Prediction CLI]

    K --> L[Transaction Failure Probability]
```

### Feature Engineering

Domain-driven features are engineered to improve the model's ability to identify transaction risk patterns.

| Feature | Description |
| :--- | :--- |
| `network_risk_score` | Numerical representation of POS network quality |
| `is_peak_hour` | Identifies transactions during peak traffic periods |
| `is_high_value_transaction` | Identifies transactions exceeding ₹10,000 |
| `customer_failure_history` | Represents recent customer transaction failure patterns |
| `is_repeated_failures` | Identifies customers with more than three consecutive failures |
| `merchant_failure_rate` | Historical merchant failure probability using Laplace-smoothed target encoding |

### Model Selection

**Algorithm:** Random Forest Classifier

Random Forest was selected because of its ability to:

- Capture nonlinear relationships.
- Process engineered numerical and categorical features.
- Handle complex operational risk patterns.
- Provide feature importance estimates.
- Perform effectively on structured tabular datasets.
- Reduce individual decision tree variance through ensemble learning.

The training pipeline incorporates class balancing techniques to address the imbalance between successful and failed transactions.

### Model Performance

| Evaluation Metric | Score |
| :--- | ---: |
| ROC-AUC Score | 0.8642 |
| Test Accuracy | 87.33% |
| Failure Precision | 41.51% |
| Failure Recall | 64.04% |
| Failure F1-Score | 50.37% |
| Evaluation Samples | 10,000 |
| Majority-Class Baseline Accuracy | 89.96% |

The additional classification metrics are calculated from the reported confusion matrix.

### Confusion Matrix

| Actual / Predicted | Success | Failure |
| :--- | ---: | ---: |
| Actual Success | 8,090 | 906 |
| Actual Failure | 361 | 643 |

### Classification Results

| Classification Outcome | Count |
| :--- | ---: |
| True Negatives (TN) | 8,090 |
| False Positives (FP) | 906 |
| False Negatives (FN) | 361 |
| True Positives (TP) | 643 |

### Performance Interpretation

The Random Forest model achieves a ROC-AUC score of **0.8642**, demonstrating its ability to distinguish between successful and failed transactions within the synthetic evaluation dataset.

The model correctly identifies 643 out of 1,004 failed transactions, resulting in a failure recall of approximately 64.04%.

Although the overall accuracy is lower than the majority-class baseline, the baseline predicts every transaction as successful and therefore detects no transaction failures.

For this reason, ROC-AUC, failure recall, precision, and false-negative rates provide important context when evaluating the model.

### Feature Importance Analysis

The reported leading predictive features are:

1. Poor Network Strength.
2. Network Risk Score.
3. Good Network Strength.
4. Merchant Failure Rate.
5. Transaction Hour.
6. Peak Hour Indicator.
7. Transaction Amount.

### Feature Importance Visualization

![Random Forest Feature Importance](plots/feature_importance.png)

Poor POS network connectivity emerged as the strongest reported predictive signal.

This result is consistent with the domain-driven rules used to generate the synthetic transaction dataset.

Detailed model evaluation results are available in:

```text
reports/model_report.md
```

---

## Project Structure

The following structure represents the documented project files and directories.

```text
Finepay_analytics/
│
├── sql/
│   ├── schema.sql
│   └── seed_master_data.sql
│
├── scripts/
│   ├── db_client.py
│   ├── seed_master_data.py
│   ├── generate_transactions.py
│   ├── run_analytics.py
│   ├── train_model.py
│   ├── generate_plots.py
│   └── predict.py
│
├── reports/
│   ├── eda_report.md
│   ├── dashboard_metrics.json
│   └── model_report.md
│
├── plots/
│   └── feature_importance.png
│
└── README.md
```

---

## Installation and Setup

### Prerequisites

Before executing the project, ensure that the following software is installed:

- Python 3.8 or later.
- MySQL Server 8.0 or later.
- Python Package Installer (pip).
- Microsoft Power BI Desktop (optional).

Python dependency compatibility may vary depending on the installed versions.

### Step 1: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### Step 2: Install Project Dependencies

```bash
python -m pip install mysql-connector-python pandas scikit-learn matplotlib joblib tabulate
```

### Step 3: Configure Database Credentials

Create or update the `.env` file with your local MySQL configuration.

```env
DB_HOST=localhost
DB_PORT=3307
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=finpay_analytics
```

**Configuration Notes:**

- Update the database credentials according to your local environment.
- MySQL commonly uses port `3306`. Use `3307` only if your local MySQL instance is configured accordingly.
- Never commit actual database credentials to GitHub.
- Use a dedicated database user with appropriate permissions where possible.

### Step 4: Initialize the Database Schema

```bash
python scripts/db_client.py -f sql/schema.sql
```

This initializes the normalized database tables, constraints, relationships, and indexes.

### Step 5: Populate Master Data

```bash
python scripts/seed_master_data.py
```

This populates the reference entities required for transaction simulation.

### Step 6: Generate Transaction Dataset

```bash
python scripts/generate_transactions.py
```

This generates and inserts 50,000 synthetic payment transactions into the MySQL database.

### Step 7: Execute Advanced SQL Analytics

```bash
python scripts/run_analytics.py
```

The analytical results are exported to:

```text
reports/eda_report.md
```

### Step 8: Train the Machine Learning Model

```bash
python scripts/train_model.py
```

The training pipeline generates:

- Trained machine learning model.
- Model evaluation metrics.
- Confusion matrix results.
- Feature importance visualization.
- Model evaluation report.

### Step 9: Generate Business Visualizations

```bash
python scripts/generate_plots.py
```

The generated visualizations are stored in:

```text
plots/
```

---

## Transaction Failure Prediction

The prediction CLI allows users to estimate transaction failure probability using the trained machine learning model.

### Command-Line Prediction

```bash
python scripts/predict.py --amount 15000 --bank SBI --payment_mode UPI --network_strength Poor --merchant_category Electronics --hour 20 --city_tier "Tier 1" --previous_failed_transactions 4 --merchant_id 5
```

### Prediction Input Parameters

| Parameter | Description |
| :--- | :--- |
| `amount` | Transaction amount |
| `bank` | Banking partner |
| `payment_mode` | Payment method |
| `network_strength` | POS network quality |
| `merchant_category` | Merchant business category |
| `hour` | Transaction hour |
| `city_tier` | Geographical city classification |
| `previous_failed_transactions` | Previous customer transaction failures |
| `merchant_id` | Merchant identifier |

### Interactive Prediction Mode

```bash
python scripts/predict.py
```

The interactive interface allows users to provide transaction information and receive an estimated transaction failure probability.

The prediction CLI demonstrates on-demand model inference. It is not a deployed live payment monitoring service.

---

## Power BI Integration

Finepay Analytics supports business intelligence reporting through pre-aggregated MySQL database views.

This approach allows reporting tools to consume structured analytical results without repeatedly performing complex transformations on raw transaction tables.

### Connection Setup

1. Install Microsoft Power BI Desktop.
2. Install the required MySQL Connector/NET driver.
3. Open Power BI Desktop.
4. Select **Get Data**.
5. Select **MySQL Database**.
6. Enter the configured MySQL server address and port.
7. Select the `finpay_analytics` database.
8. Authenticate using your database credentials.
9. Import the required analytical SQL views.

### Available SQL Views

| Database View | Business Purpose |
| :--- | :--- |
| `view_bank_success_rates` | Bank-wise transaction reliability |
| `view_payment_mode_failure_rates` | Payment method failure analysis |
| `view_hourly_failure_trend` | Hourly operational failure trends |
| `view_merchant_revenue_losses` | Failed transaction value by merchant |
| `view_failure_reasons_distribution` | Transaction failure root-cause analysis |
| `view_top_merchants_revenue` | Merchant transaction value rankings |

### Recommended Dashboard Architecture

#### Page 1: Executive Overview

**KPI Cards:**

- Total Transactions.
- Successful Transactions.
- Failed Transactions.
- Transaction Success Rate.
- Transaction Failure Rate.
- Successful Transaction Value.
- Failed Transaction Value.

**Recommended Visualizations:**

- Transaction outcome donut chart.
- Hourly transaction failure trend.
- Executive KPI cards.

#### Page 2: Merchant Analytics

**Recommended Visualizations:**

- Successful versus failed transaction value by merchant category.
- Top 10 merchants by successful transaction value.
- Merchant performance comparison.
- Merchant-level transaction failure analysis.

#### Page 3: Banking and Payment Analytics

**Recommended Visualizations:**

- Bank-wise transaction success rates.
- Payment mode failure rates.
- Transaction failure reason distribution.
- Banking gateway performance comparison.

#### Page 4: Predictive Machine Learning Insights

**Recommended Visualizations:**

- Random Forest feature importance.
- ROC-AUC score.
- Model accuracy.
- Failure precision and recall.
- Operational risk indicators.

Import the generated feature importance visualization from:

```text
plots/feature_importance.png
```

Dashboard refresh behavior depends on the configured Power BI connection and refresh settings.

---

## Limitations

The current implementation is designed as an educational and analytical demonstration.

Important limitations include:

- The dataset is synthetically generated.
- Simulation rules represent predefined assumptions rather than measured industry failure rates.
- Model performance on synthetic data does not establish real-world predictive performance.
- Historical features must be calculated using information available before each transaction to prevent data leakage.
- Target encoding and training/evaluation splits require validation to ensure reliable model assessment.
- Estimated failure probabilities require calibration before operational use.
- Failed transaction value does not necessarily represent permanent revenue loss.
- The prediction interface currently demonstrates CLI-based inference rather than production deployment.

---

## Future Roadmap

The following enhancements are proposed for future development.

### Data Engineering

- [ ] Automated data validation pipeline.
- [ ] Incremental transaction processing.
- [ ] Real-time event streaming integration.
- [ ] Automated database migrations.
- [ ] Large-scale transaction dataset support.

### Machine Learning

- [ ] XGBoost and LightGBM model comparison.
- [ ] Hyperparameter optimization.
- [ ] Time-based model validation.
- [ ] Precision-recall curve analysis.
- [ ] Probability calibration.
- [ ] Model explainability using SHAP.
- [ ] Model drift detection.

### Backend and Deployment

- [ ] REST API for transaction failure prediction.
- [ ] FastAPI-based inference service.
- [ ] Docker containerization.
- [ ] Automated testing.
- [ ] CI/CD pipeline.
- [ ] Model versioning.
- [ ] Application monitoring and logging.

### Business Intelligence

- [ ] Interactive web-based analytics dashboard.
- [ ] Automated dashboard refresh.
- [ ] Merchant-level risk monitoring.
- [ ] Operational alerting system.
- [ ] Advanced transaction anomaly detection.

---

## Contributing

Contributions, technical feedback, and improvement suggestions are welcome.

Potential contribution areas include:

- Data engineering.
- Database optimization.
- Advanced SQL analytics.
- Machine learning improvements.
- Feature engineering.
- Business intelligence.
- Automated testing.
- Technical documentation.

### Contribution Workflow

1. Open an issue describing the proposed improvement.
2. Fork the repository.
3. Create a dedicated feature branch.
4. Implement the proposed changes.
5. Test the changes locally.
6. Submit a pull request with a clear description.

### Branch Naming Convention

```text
feature/feature-name
fix/issue-description
docs/documentation-update
refactor/component-name
```

### Commit Message Convention

```text
feat: add new functionality
fix: resolve existing issue
docs: update documentation
refactor: improve code structure
test: add or update tests
chore: update project configuration
```

Contributors should not include actual customer information, payment credentials, confidential transaction records, or database secrets.

---

## License

Refer to the repository's license file, if available, for the applicable usage and distribution terms.

An explicit license should be selected before distributing the project as open-source software.

---

## Acknowledgements

This project is inspired by the operational challenges encountered in modern digital payment processing ecosystems.

It demonstrates the practical application of:

- Data Engineering.
- Relational Database Design.
- Advanced SQL Analytics.
- Business Intelligence.
- Predictive Machine Learning.
- Financial Technology Analytics.

The project is intended for educational, research, and portfolio purposes.

---

<div align="center">

### Finepay Analytics

**Transforming Transaction Data into Actionable Intelligence**

Data Engineering · SQL Analytics · Business Intelligence · Machine Learning

If you find this project useful, consider giving the repository a star.

</div>
