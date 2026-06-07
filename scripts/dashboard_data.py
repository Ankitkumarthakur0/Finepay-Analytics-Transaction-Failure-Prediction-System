import os
import json
import datetime
import mysql.connector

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

def fetch_dashboard_kpis():
    print(f"Connecting to MySQL database '{DB_NAME}' to compile dashboard metrics...")
    conn = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )
    cursor = conn.cursor(dictionary=True)
    
    metrics = {
        'generated_at': datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'summary': {},
        'bank_performance': [],
        'payment_mode_performance': [],
        'merchant_category_losses': [],
        'hourly_trend': []
    }
    
    # 1. Core Summary Metrics
    cursor.execute("""
        SELECT 
            COUNT(*) as total_transactions,
            SUM(CASE WHEN transaction_status = 'Success' THEN 1 ELSE 0 END) as successful_tx,
            SUM(CASE WHEN transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_tx,
            ROUND(SUM(CASE WHEN transaction_status = 'Success' THEN transaction_amount ELSE 0 END), 2) as revenue_realized,
            ROUND(SUM(CASE WHEN transaction_status = 'Failure' THEN transaction_amount ELSE 0 END), 2) as revenue_lost
        FROM transactions
    """)
    summary = cursor.fetchone()
    if summary and summary['total_transactions'] > 0:
        summary['success_rate_pct'] = round((summary['successful_tx'] / summary['total_transactions']) * 100, 2)
        summary['loss_rate_pct'] = round((summary['revenue_lost'] / (summary['revenue_realized'] + summary['revenue_lost'])) * 100, 2)
        metrics['summary'] = summary
        
    # 2. Bank Performance
    cursor.execute("""
        SELECT 
            bank_name,
            total_transactions as total_tx,
            success_rate
        FROM view_bank_success_rates
        ORDER BY success_rate DESC
    """)
    metrics['bank_performance'] = cursor.fetchall()
    
    # 3. Payment Mode Performance
    cursor.execute("""
        SELECT 
            payment_mode_name,
            total_transactions as total_tx,
            failure_rate
        FROM view_payment_mode_failure_rates
        ORDER BY failure_rate DESC
    """)
    metrics['payment_mode_performance'] = cursor.fetchall()
    
    # 4. Merchant Category Revenue Losses
    cursor.execute("""
        SELECT 
            merchant_category,
            revenue_lost_inr as revenue_lost,
            ROUND(revenue_lost_inr + revenue_realized_inr, 2) as total_attempted
        FROM view_merchant_revenue_losses
        ORDER BY revenue_lost DESC
    """)
    metrics['merchant_category_losses'] = cursor.fetchall()
    
    # 5. Hourly Failure Trend
    cursor.execute("""
        SELECT 
            transaction_hour as hour,
            total_transactions as total_tx,
            failure_rate
        FROM view_hourly_failure_trend
        ORDER BY hour
    """)
    metrics['hourly_trend'] = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return metrics

import decimal

class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, decimal.Decimal):
            return float(obj)
        return super(DecimalEncoder, self).default(obj)

def main():
    try:
        metrics = fetch_dashboard_kpis()
        
        # Save to reports/dashboard_metrics.json
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports')
        os.makedirs(reports_dir, exist_ok=True)
        out_path = os.path.join(reports_dir, 'dashboard_metrics.json')
        
        with open(out_path, 'w', encoding='utf-8') as f:
            json.dump(metrics, f, indent=4, cls=DecimalEncoder)
            
        print("\n" + "="*60)
        print(f"SUCCESS: Dashboard KPI metrics compiled successfully!")
        print(f"Metrics saved in JSON format to: {out_path}")
        print("="*60)
        
        # Print a nice summary on console
        sum_m = metrics['summary']
        print(f"\n--- Executive Summary ---")
        print(f"Total Transactions Processed: {sum_m['total_transactions']:,}")
        print(f"System Success Rate:         {sum_m['success_rate_pct']}%")
        print(f"Revenue Successfully Settled: {sum_m['revenue_realized']:,.2f} INR")
        print(f"Revenue Lost to Failures:     {sum_m['revenue_lost']:,.2f} INR ({sum_m['loss_rate_pct']}% loss rate)")
        print(f"-------------------------\n")
        
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please configure the correct password and credentials in the '.env' file.")
        print("Then run this script manually using: python scripts/dashboard_data.py")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
