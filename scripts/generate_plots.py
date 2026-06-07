import os
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt

# Custom Design Palette
SUCCESS_COLOR = "#2A9D8F"
FAILURE_COLOR = "#E76F51"
NEUTRAL_COLOR = "#264653"
WARNING_COLOR = "#F4A261"
GRID_COLOR = "#E5E5E5"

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

def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

def apply_chart_style(ax, title, xlabel, ylabel):
    ax.set_title(title, fontsize=14, fontweight='bold', pad=15, color=NEUTRAL_COLOR)
    ax.set_xlabel(xlabel, fontsize=11, fontweight='semibold', labelpad=8, color=NEUTRAL_COLOR)
    ax.set_ylabel(ylabel, fontsize=11, fontweight='semibold', labelpad=8, color=NEUTRAL_COLOR)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#CCCCCC')
    ax.spines['bottom'].set_color('#CCCCCC')
    ax.tick_params(colors=NEUTRAL_COLOR, labelsize=10)

def generate_hourly_failure_trend(conn, plots_dir):
    print("Generating hourly_failure_trend.png...")
    query = """
        SELECT
            HOUR(t.transaction_timestamp) as transaction_hour,
            COUNT(t.transaction_id) as total_transactions,
            SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) as failed_transactions,
            ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
        FROM transactions t
        GROUP BY HOUR(t.transaction_timestamp)
        ORDER BY transaction_hour;
    """
    df = pd.read_sql(query, conn)
    
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df['transaction_hour'], df['failure_rate'], marker='o', color=FAILURE_COLOR, linewidth=2.5, label='Failure Rate (%)')
    ax.fill_between(df['transaction_hour'], df['failure_rate'], color=FAILURE_COLOR, alpha=0.15)
    
    apply_chart_style(ax, "Hourly Transaction Failure Trend (24h)", "Hour of Day (24-hour Format)", "Failure Rate (%)")
    ax.set_xticks(range(0, 24))
    ax.grid(True, linestyle='--', alpha=0.5, color=GRID_COLOR)
    
    # Highlight peak hours
    ax.axvspan(18, 22, color=WARNING_COLOR, alpha=0.1, label='Peak Hours (18:00 - 22:00)')
    ax.legend(frameon=False, loc='upper left')
    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'hourly_failure_trend.png'), dpi=300)
    plt.close()

def generate_bank_success_rates(conn, plots_dir):
    print("Generating bank_success_rates.png...")
    query = """
        SELECT
            b.bank_name,
            ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as success_rate
        FROM transactions t
        JOIN banks b ON t.bank_id = b.bank_id
        GROUP BY b.bank_name
        ORDER BY success_rate DESC;
    """
    df = pd.read_sql(query, conn)
    
    fig, ax = plt.subplots(figsize=(10, 5.5))
    bars = ax.bar(df['bank_name'], df['success_rate'], color=SUCCESS_COLOR, width=0.6, edgecolor='none')
    
    apply_chart_style(ax, "Transaction Success Rates Across Banks", "Banking Gateway", "Success Rate (%)")
    ax.set_ylim(
        df['success_rate'].min() - 1,
        df['success_rate'].max() + 1
    )  # dynamic scaling to highlight differences without clipping
    ax.grid(axis='y', linestyle='--', alpha=0.5, color=GRID_COLOR)
    
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.2f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),  # 3 points vertical offset
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, color=NEUTRAL_COLOR, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'bank_success_rates.png'), dpi=300)
    plt.close()

def generate_merchant_revenue_losses(conn, plots_dir):
    print("Generating merchant_revenue_losses.png...")
    query = """
        SELECT
            m.merchant_category,
            ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN t.transaction_amount ELSE 0 END) / 1000000.0, 2) as revenue_lost_millions,
            ROUND(SUM(CASE WHEN t.transaction_status = 'Success' THEN t.transaction_amount ELSE 0 END) / 1000000.0, 2) as revenue_realized_millions
        FROM transactions t
        JOIN merchants m ON t.merchant_id = m.merchant_id
        GROUP BY m.merchant_category
        ORDER BY revenue_lost_millions DESC;
    """
    df = pd.read_sql(query, conn)
    df = df.iloc[::-1]  # Reverse to show highest loss on top in horizontal plot
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    y = range(len(df['merchant_category']))
    height = 0.35
    
    rects1 = ax.barh([val - height/2 for val in y], df['revenue_realized_millions'], height, label='Revenue Realized (M INR)', color=SUCCESS_COLOR)
    rects2 = ax.barh([val + height/2 for val in y], df['revenue_lost_millions'], height, label='Revenue Lost (M INR)', color=FAILURE_COLOR)
    
    apply_chart_style(ax, "Financial Impact: Revenue Realized vs Lost by Industry", "Revenue (Million INR)", "Merchant Category")
    ax.set_yticks(y)
    ax.set_yticklabels(df['merchant_category'])
    ax.grid(axis='x', linestyle='--', alpha=0.5, color=GRID_COLOR)
    ax.legend(frameon=False, loc='lower right')
    
    # Add values on top of bars
    for rect in rects1:
        width = rect.get_width()
        ax.annotate(f'{width:.1f}M',
                    xy=(width, rect.get_y() + rect.get_height() / 2),
                    xytext=(3, 0),  # 3 points horizontal offset
                    textcoords="offset points",
                    ha='left', va='center', fontsize=8, color=NEUTRAL_COLOR)
                    
    for rect in rects2:
        width = rect.get_width()
        ax.annotate(f'{width:.1f}M',
                    xy=(width, rect.get_y() + rect.get_height() / 2),
                    xytext=(3, 0),
                    textcoords="offset points",
                    ha='left', va='center', fontsize=8, color=NEUTRAL_COLOR, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'merchant_revenue_losses.png'), dpi=300)
    plt.close()

def generate_payment_mode_failure_rates(conn, plots_dir):
    print("Generating payment_mode_failure_rates.png...")
    query = """
        SELECT
            pm.payment_mode_name,
            ROUND(SUM(CASE WHEN t.transaction_status = 'Failure' THEN 1 ELSE 0 END) * 100.0 / COUNT(t.transaction_id), 2) as failure_rate
        FROM transactions t
        JOIN payment_modes pm ON t.payment_mode_id = pm.payment_mode_id
        GROUP BY pm.payment_mode_name
        ORDER BY failure_rate DESC;
    """
    df = pd.read_sql(query, conn)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(df['payment_mode_name'], df['failure_rate'], color=NEUTRAL_COLOR, width=0.5, edgecolor='none')
    
    # Highlight highest failure rate mode with FAILURE_COLOR
    if len(bars) > 0:
        bars[0].set_color(FAILURE_COLOR)
        
    apply_chart_style(ax, "Transaction Failure Rates by Payment Mode", "Payment Method", "Failure Rate (%)")
    ax.set_ylim(
        df['failure_rate'].min() - 1,
        df['failure_rate'].max() + 1
    )  # dynamic scaling to zoom in dynamically based on data
    ax.grid(axis='y', linestyle='--', alpha=0.5, color=GRID_COLOR)
    
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.2f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=9, color=NEUTRAL_COLOR, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'payment_mode_failure_rates.png'), dpi=300)
    plt.close()

def generate_failure_reasons_distribution(conn, plots_dir):
    print("Generating failure_reasons_distribution.png...")
    query = """
        SELECT
            fr.reason_name,
            COUNT(t.transaction_id) as failure_count
        FROM transactions t
        JOIN failure_reasons fr ON t.reason_id = fr.reason_id
        WHERE t.transaction_status = 'Failure'
        GROUP BY fr.reason_name
        ORDER BY failure_count DESC;
    """
    df = pd.read_sql(query, conn)
    df = df.iloc[::-1]  # reverse for horizontal chart
    
    fig, ax = plt.subplots(figsize=(10, 5.5))
    bars = ax.barh(df['reason_name'], df['failure_count'], color=WARNING_COLOR, height=0.6, edgecolor='none')
    
    apply_chart_style(ax, "Most Common Causes of Transaction Failures", "Failure Count", "Failure Reason")
    ax.grid(axis='x', linestyle='--', alpha=0.5, color=GRID_COLOR)
    
    for bar in bars:
        width = bar.get_width()
        ax.annotate(f'{width:,}',
                    xy=(width, bar.get_y() + bar.get_height() / 2),
                    xytext=(3, 0),
                    textcoords="offset points",
                    ha='left', va='center', fontsize=9, color=NEUTRAL_COLOR, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'failure_reasons_distribution.png'), dpi=300)
    plt.close()

def generate_top_merchants_revenue(conn, plots_dir):
    print("Generating top_merchants_revenue.png (Optional)...")
    query = """
        SELECT
            m.merchant_name,
            ROUND(SUM(t.transaction_amount) / 1000000.0, 2) as total_revenue_millions
        FROM transactions t
        JOIN merchants m ON t.merchant_id = m.merchant_id
        WHERE t.transaction_status = 'Success'
        GROUP BY m.merchant_name
        ORDER BY total_revenue_millions DESC
        LIMIT 10;
    """
    df = pd.read_sql(query, conn)
    df = df.iloc[::-1]  # reverse for horizontal chart
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.barh(df['merchant_name'], df['total_revenue_millions'], color=SUCCESS_COLOR, height=0.6, edgecolor='none')
    
    apply_chart_style(ax, "Top 10 Merchants by Realized Revenue", "Revenue (Million INR)", "Merchant Partner")
    ax.grid(axis='x', linestyle='--', alpha=0.5, color=GRID_COLOR)
    
    for bar in bars:
        width = bar.get_width()
        ax.annotate(f'{width:.2f}M',
                    xy=(width, bar.get_y() + bar.get_height() / 2),
                    xytext=(3, 0),
                    textcoords="offset points",
                    ha='left', va='center', fontsize=8, color=NEUTRAL_COLOR, fontweight='bold')
                    
    plt.tight_layout()
    plt.savefig(os.path.join(plots_dir, 'top_merchants_revenue.png'), dpi=300)
    plt.close()

def main():
    plots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'plots')
    os.makedirs(plots_dir, exist_ok=True)
    
    try:
        print("Connecting to MySQL...")
        conn = get_db_connection()
        
        # Set interactive mode off to avoid GUI popups in backend execution
        plt.switch_backend('Agg')
        
        # Generate all requested visualizations
        generate_hourly_failure_trend(conn, plots_dir)
        generate_bank_success_rates(conn, plots_dir)
        generate_merchant_revenue_losses(conn, plots_dir)
        generate_payment_mode_failure_rates(conn, plots_dir)
        generate_failure_reasons_distribution(conn, plots_dir)
        generate_top_merchants_revenue(conn, plots_dir)
        
        conn.close()
        print("\n" + "="*60)
        print("SUCCESS: All analytics charts have been successfully generated!")
        print(f"Images are saved in: {plots_dir}")
        print("="*60 + "\n")
        
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please verify the credentials in the '.env' file.")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
