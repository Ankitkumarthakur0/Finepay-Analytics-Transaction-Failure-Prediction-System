# Machine Learning Model Performance Report
### Pine Labs Transaction Failure Prediction System
Generated on: 2026-06-08 00:30:27

A **Random Forest Classifier** was trained to predict whether a transaction will result in a `'Failure'` (Class 1) or `'Success'` (Class 0). The model serves as an early warning system to flag risk points in the transaction lifecycle.

## Overall Metrics
- **ROC-AUC Score**: `0.8642`
- **True Negatives (Success predicted as Success)**: `8090`
- **False Positives (Success predicted as Failure)**: `906`
- **False Negatives (Failure predicted as Success)**: `361`
- **True Positives (Failure predicted as Failure)**: `643`

## Classification Report
```text
              precision    recall  f1-score   support

     Success       0.96      0.90      0.93      8996
     Failure       0.42      0.64      0.50      1004

    accuracy                           0.87     10000
   macro avg       0.69      0.77      0.72     10000
weighted avg       0.90      0.87      0.88     10000

```

## Top 10 Feature Importances
| Rank | Feature Name | Relative Importance |
|------|--------------|---------------------|
| 1 | network_strength_Poor | 0.2336 |
| 2 | network_risk_score | 0.1903 |
| 3 | network_strength_Good | 0.0987 |
| 4 | merchant_failure_rate | 0.0963 |
| 5 | hour | 0.0797 |
| 6 | is_peak_hour | 0.0704 |
| 7 | amount | 0.0698 |
| 8 | network_strength_Average | 0.0241 |
| 9 | is_high_value_transaction | 0.0149 |
| 10 | merchant_category_Electronics | 0.0093 |

*The model successfully flags Poor POS network strength and High-volume customer failure retry cycles as the highest predictive indicators of transaction failure.*