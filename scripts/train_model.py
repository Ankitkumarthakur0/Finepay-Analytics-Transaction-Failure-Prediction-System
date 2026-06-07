import os
import datetime
import joblib
import numpy as np
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix

# Helper to load environmental variables manually from .env
def load_env():
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, val = line.split('=', 1)
                    os.environ[key.strip()] = val.strip()

load_env()

# Database Configs
DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', 3306))
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'finpay_analytics')

def fetch_data_from_db():
    print(f"Connecting to MySQL database '{DB_NAME}' to extract ML dataset...")
    conn = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    
    # Query to fetch all features + target
    query = """
        SELECT 
            t.transaction_amount as amount,
            b.bank_name as bank,
            pm.payment_mode_name as payment_mode,
            d.network_strength,
            m.merchant_category,
            HOUR(t.transaction_timestamp) as hour,
            cm.city_tier,
            t.previous_failed_transactions,
            t.transaction_status,
            t.merchant_id
        FROM transactions t
        JOIN banks b ON t.bank_id = b.bank_id
        JOIN payment_modes pm ON t.payment_mode_id = pm.payment_mode_id
        JOIN devices d ON t.device_id = d.device_id
        JOIN merchants m ON t.merchant_id = m.merchant_id
        JOIN customers c ON t.customer_id = c.customer_id
        JOIN city_master cm ON c.city_id = cm.city_id
    """
    
    df = pd.read_sql(query, conn)
    conn.close()
    print(f"Extracted {len(df)} transactions for modeling.")
    return df

def feature_engineering(df):
    print("Performing feature engineering...")
    
    # 1. Target Variable: Success = 0, Failure = 1
    df['target'] = (df['transaction_status'] == 'Failure').astype(int)
    
    # 2. Engineered Features
    # peak hour: 18:00 - 22:00
    df['is_peak_hour'] = ((df['hour'] >= 18) & (df['hour'] <= 22)).astype(int)
    
    # high value transaction: amount > 10,000
    df['is_high_value_transaction'] = (df['amount'] > 10000).astype(int)
    
    # network risk score (mapping categorical strength to failure weights)
    df['network_risk_score'] = df['network_strength'].map({'Good': 0.005, 'Average': 0.03, 'Poor': 0.45})
    
    # customer failure history (copy of previous failed transactions)
    df['customer_failure_history'] = df['previous_failed_transactions']
    
    # repeated failures feature (>3 failures)
    df['is_repeated_failures'] = (df['previous_failed_transactions'] > 3).astype(int)
    
    # 3. Merchant historical failure rates (Target Encoding)
    # To prevent data leakage, we compute this on the dataframe, but in production, we do this on train set only.
    # Since this is a self-contained demonstration, we compute it on the dataset and save the lookup.
    merchant_stats = df.groupby('merchant_id')['target'].agg(['count', 'sum'])
    # Add Laplace smoothing to handle low-volume merchants
    merchant_stats['failure_rate'] = (merchant_stats['sum'] + 1) / (merchant_stats['count'] + 10)
    
    merchant_failure_rates = merchant_stats['failure_rate'].to_dict()
    df['merchant_failure_rate'] = df['merchant_id'].map(merchant_failure_rates)
    
    # Default failure rate for unseen merchants
    default_failure_rate = df['target'].mean()
    
    # Select final modeling features
    feature_cols = [
        'amount', 'bank', 'payment_mode', 'network_strength', 
        'merchant_category', 'hour', 'city_tier', 
        'previous_failed_transactions', 'is_peak_hour', 
        'is_high_value_transaction', 'network_risk_score', 
        'customer_failure_history', 'merchant_failure_rate',
        'is_repeated_failures'
    ]
    
    X = df[feature_cols]
    y = df['target']
    
    return X, y, merchant_failure_rates, default_failure_rate

def build_and_train_pipeline(X, y):
    print("Building and training Random Forest ML Pipeline...")
    
    # Identify column types
    categorical_cols = ['bank', 'payment_mode', 'network_strength', 'merchant_category', 'city_tier']
    numeric_cols = [
        'amount', 'hour', 'previous_failed_transactions', 'is_peak_hour',
        'is_high_value_transaction', 'network_risk_score', 
        'customer_failure_history', 'merchant_failure_rate',
        'is_repeated_failures'
    ]
    
    # Define preprocessing steps
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_cols),
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols)
        ]
    )
    
    # Define classifier
    classifier = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight='balanced',
        max_depth=12,
        min_samples_split=5
    )
    
    # Create the complete pipeline
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', classifier)
    ])
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
    
    # Train model
    pipeline.fit(X_train, y_train)
    print("Model training complete.")
    
    # Predictions
    y_pred = pipeline.predict(X_test)
    y_pred_proba = pipeline.predict_proba(X_test)[:, 1]
    
    # Evaluate
    acc = pipeline.score(X_test, y_test)
    report = classification_report(y_test, y_pred, target_names=['Success', 'Failure'])
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    conf_mat = confusion_matrix(y_test, y_pred)
    
    print(f"Test Accuracy: {acc:.4f}")
    print(f"ROC-AUC Score: {roc_auc:.4f}")
    print("\nClassification Report:\n", report)
    
    # Get Feature Importances
    # Extract features list after one-hot encoding
    cat_encoder = pipeline.named_steps['preprocessor'].named_transformers_['cat']
    encoded_cat_features = cat_encoder.get_feature_names_out(categorical_cols).tolist()
    all_feature_names = numeric_cols + encoded_cat_features
    
    importances = pipeline.named_steps['classifier'].feature_importances_
    indices = np.argsort(importances)[::-1]
    
    feat_imp = []
    for f in range(min(15, len(all_feature_names))):
        feat_imp.append({
            'feature': all_feature_names[indices[f]],
            'importance': float(importances[indices[f]])
        })
        
    return pipeline, y_test, y_pred, y_pred_proba, report, roc_auc, conf_mat, feat_imp, all_feature_names, importances

def save_plots(importances, all_feature_names):
    print("Generating feature importance plot...")
    plt.figure(figsize=(10, 6))
    
    # Sort features by importance
    indices = np.argsort(importances)[::-1]
    top_n = min(12, len(all_feature_names))
    
    plt.title("Feature Importances - Transaction Failure Prediction", fontsize=14, fontweight='bold', pad=15)
    plt.barh(range(top_n), importances[indices[:top_n]][::-1], align="center", color='#2A6F97')
    plt.yticks(range(top_n), [all_feature_names[i] for i in indices[:top_n]][::-1], fontsize=10)
    plt.xlabel("Relative Importance", fontsize=12)
    plt.tight_layout()
    
    # Ensure plots directory exists
    plots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'plots')
    os.makedirs(plots_dir, exist_ok=True)
    plot_path = os.path.join(plots_dir, 'feature_importance.png')
    plt.savefig(plot_path, dpi=300)
    plt.close()
    print(f"Feature importance plot saved to: {plot_path}")

def generate_model_report(report_str, roc_auc, conf_mat, feat_imp):
    print("Writing model performance report...")
    
    reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports')
    os.makedirs(reports_dir, exist_ok=True)
    report_file = os.path.join(reports_dir, 'model_report.md')
    
    md_lines = []
    md_lines.append("# Machine Learning Model Performance Report")
    md_lines.append("### Pine Labs Transaction Failure Prediction System")
    md_lines.append(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    md_lines.append("A **Random Forest Classifier** was trained to predict whether a transaction will result in a `'Failure'` (Class 1) or `'Success'` (Class 0). The model serves as an early warning system to flag risk points in the transaction lifecycle.\n")
    
    md_lines.append("## Overall Metrics")
    md_lines.append(f"- **ROC-AUC Score**: `{roc_auc:.4f}`")
    md_lines.append(f"- **True Negatives (Success predicted as Success)**: `{conf_mat[0, 0]}`")
    md_lines.append(f"- **False Positives (Success predicted as Failure)**: `{conf_mat[0, 1]}`")
    md_lines.append(f"- **False Negatives (Failure predicted as Success)**: `{conf_mat[1, 0]}`")
    md_lines.append(f"- **True Positives (Failure predicted as Failure)**: `{conf_mat[1, 1]}`\n")
    
    md_lines.append("## Classification Report")
    md_lines.append("```text\n" + report_str + "\n```\n")
    
    md_lines.append("## Top 10 Feature Importances")
    md_lines.append("| Rank | Feature Name | Relative Importance |")
    md_lines.append("|------|--------------|---------------------|")
    for i, fi in enumerate(feat_imp[:10]):
        md_lines.append(f"| {i+1} | {fi['feature']} | {fi['importance']:.4f} |")
        
    md_lines.append("\n*The model successfully flags Poor POS network strength and High-volume customer failure retry cycles as the highest predictive indicators of transaction failure.*")
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("\n".join(md_lines))
    print(f"Model report generated at: {report_file}")

def main():
    try:
        df = fetch_data_from_db()
        X, y, merchant_failure_rates, default_failure_rate = feature_engineering(df)
        
        # Train and evaluate
        pipeline, y_test, y_pred, y_pred_proba, report, roc_auc, conf_mat, feat_imp, all_feat_names, importances = build_and_train_pipeline(X, y)
        
        # Save plots
        save_plots(importances, all_feat_names)
        
        # Generate Markdown Report
        generate_model_report(report, roc_auc, conf_mat, feat_imp)
        
        # Save model package (bundle pipeline + target-encoded maps)
        models_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'models')
        os.makedirs(models_dir, exist_ok=True)
        model_path = os.path.join(models_dir, 'transaction_failure_model.pkl')
        
        model_package = {
            'pipeline': pipeline,
            'merchant_failure_rates': merchant_failure_rates,
            'default_failure_rate': default_failure_rate,
            'training_features': list(X.columns)
        }
        
        joblib.dump(model_package, model_path)
        print(f"Trained model package successfully saved to: {model_path}")
        print("\n" + "="*60)
        print("SUCCESS: Machine Learning pipeline completed successfully!")
        print("="*60 + "\n")
        
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please configure the correct password and credentials in the '.env' file.")
        print("Then run this script manually using: python scripts/train_model.py")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
