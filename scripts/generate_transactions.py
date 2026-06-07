import os
import random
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

def fetch_master_data(cursor):
    """Fetch all master table IDs and attributes needed for transaction generation."""
    print("Reading master data from database...")
    
    # 1. Customers (fetching with onboarding dates to enable strict validation checks)
    cursor.execute("SELECT customer_id, customer_since FROM customers")
    customers_raw = cursor.fetchall()
    customer_onboarding = {row[0]: row[1] for row in customers_raw}
    customers = list(customer_onboarding.keys())
    
    # 2. Merchants & their categories
    cursor.execute("SELECT merchant_id, merchant_category FROM merchants")
    merchants = cursor.fetchall()  # List of (merchant_id, category)
    
    # 3. Banks
    cursor.execute("SELECT bank_id, bank_name FROM banks")
    banks = cursor.fetchall()  # List of (bank_id, bank_name)
    
    # 4. Payment Modes
    cursor.execute("SELECT payment_mode_id, payment_mode_name FROM payment_modes")
    payment_modes = cursor.fetchall()  # List of (payment_mode_id, payment_mode_name)
    
    # 5. Failure Reasons
    cursor.execute("SELECT reason_id, reason_name FROM failure_reasons")
    reasons = cursor.fetchall()
    reasons_dict = {row[1]: row[0] for row in reasons}  # Name -> ID
    
    # 6. Devices grouped by merchant (since device is linked to merchant)
    cursor.execute("SELECT device_id, merchant_id, network_strength FROM devices")
    devices_raw = cursor.fetchall()
    
    merchant_devices = {}
    for dev_id, merch_id, net_strength in devices_raw:
        if merch_id not in merchant_devices:
            merchant_devices[merch_id] = []
        merchant_devices[merch_id].append({'id': dev_id, 'network': net_strength})
        
    return customers, customer_onboarding, merchants, banks, payment_modes, reasons_dict, merchant_devices

def generate_transactions(customers, customer_onboarding, merchants, banks, payment_modes, reasons_dict, merchant_devices, num_transactions=50000):
    print(f"Generating {num_transactions} transactions with Pine Labs rules...")
    random.seed(42)  # For reproducible dataset
    
    # We want to generate transactions over the last 30 days
    now = datetime.datetime.now()
    start_date = now - datetime.timedelta(days=30)
    
    # Generate random timestamps and sort them to simulate chronological processing
    print("Simulating chronological timestamps...")
    timestamps = []
    for _ in range(num_transactions):
        # We model transaction hourly density (more transactions during peak hours 18:00 - 22:00, and lunch hours 12:00 - 14:00)
        rand_sec = random.randint(0, 30 * 24 * 3600)
        t = start_date + datetime.timedelta(seconds=rand_sec)
        timestamps.append(t)
    
    # Sort chronologically so we can track previous failures per customer realistically
    timestamps.sort()
    
    # Track recent failure counts for customers to implement Rule 5
    customer_failures = {c: 0 for c in customers}
    
    transactions_data = []
    
    # Loop through each timestamp
    for idx, t in enumerate(timestamps):
        customer_id = random.choice(customers)
        merchant_id, category = random.choice(merchants)
        
        # Validation check: Transaction must occur on or after customer registration date
        customer_since = customer_onboarding[customer_id]
        if t.date() < customer_since:
            raise ValueError(
                f"Data Consistency Violation: Transaction timestamp {t} is before customer "
                f"(ID: {customer_id}) onboarding date {customer_since}!"
            )
        
        # Select device belonging to this merchant
        m_devs = merchant_devices.get(merchant_id)
        if not m_devs:
            # Fallback if merchant has no devices (shouldn't happen with our seed)
            device_id = 1
            network_strength = 'Good'
        else:
            dev = random.choice(m_devs)
            device_id = dev['id']
            network_strength = dev['network']
            
        bank_id, bank_name = random.choice(banks)
        payment_mode_id, pm_name = random.choice(payment_modes)
        
        # Indian Rupees amount distribution based on merchant category
        if category == 'Grocery':
            amount = round(random.uniform(50, 4000), 2)
        elif category == 'Electronics':
            amount = round(random.uniform(3000, 95000), 2)
        elif category == 'Restaurant':
            amount = round(random.uniform(150, 6000), 2)
        elif category == 'Pharmacy':
            amount = round(random.uniform(50, 5000), 2)
        else:  # Fashion
            amount = round(random.uniform(400, 18000), 2)
            
        hour = t.hour
        prev_failed = customer_failures[customer_id]
        
        # Apply failure rules to determine final probability
        # 1. Base network failure probability
        if network_strength == 'Poor':
            fail_prob = 0.45  # Rule 1 (optimized from 0.35)
        elif network_strength == 'Average':
            fail_prob = 0.03  # Optimized from 0.10
        else:
            fail_prob = 0.005  # Rule 2 (optimized from 0.02)
            
        # 2. Rule 3: Peak Hour Failure (18:00 - 22:00)
        is_peak = 18 <= hour <= 22
        if is_peak:
            fail_prob += 0.10  # Optimized from 0.15
            
        # 3. Rule 4: High Value Transaction (amount > 10,000)
        is_high_val = amount > 10000
        if is_high_val:
            fail_prob += 0.05  # Optimized from 0.10
            
        # 4. Rule 5: Repeated customer failures (> 3)
        if prev_failed > 3:
            fail_prob += 0.50  # Optimized from 0.40
            
        # Bound probability between 0 and 0.95 (always leave 5% chance of success for system limits)
        fail_prob = min(0.95, fail_prob)
        
        # Roll dice
        is_fail = random.random() < fail_prob
        
        if is_fail:
            status = 'Failure'
            
            # Select realistic reason based on dominant risk factor
            reason_candidates = []
            reason_weights = []
            
            if network_strength == 'Poor':
                reason_candidates.extend(['Network Error', 'Timeout'])
                reason_weights.extend([0.6, 0.4])
            if is_peak:
                reason_candidates.extend(['Bank Server Down', 'Timeout'])
                reason_weights.extend([0.5, 0.5])
            if is_high_val:
                reason_candidates.extend(['Insufficient Balance', 'Fraud Block'])
                reason_weights.extend([0.7, 0.3])
            if prev_failed > 3:
                reason_candidates.extend(['Fraud Block', 'Wrong PIN'])
                reason_weights.extend([0.6, 0.4])
                
            # If no rule was triggered or to add generic failures
            reason_candidates.extend(['Wrong PIN', 'Insufficient Balance', 'Card Expired', 'Limit Exceeded', 'Invalid CVV'])
            reason_weights.extend([0.2, 0.3, 0.1, 0.3, 0.1])
            
            # Normalize weights
            total_w = sum(reason_weights)
            norm_weights = [w/total_w for w in reason_weights]
            
            reason_name = random.choices(reason_candidates, weights=norm_weights)[0]
            reason_id = reasons_dict[reason_name]
            
            # Increment customer failure count (simulating consecutive attempts)
            customer_failures[customer_id] += 1
        else:
            status = 'Success'
            reason_id = None
            # Reset failure count on success
            customer_failures[customer_id] = 0
            
        transactions_data.append((
            customer_id, merchant_id, bank_id, payment_mode_id, device_id, reason_id,
            amount, t, status, prev_failed
        ))
        
    return transactions_data

def insert_transactions_batch(conn, cursor, transactions):
    print("Inserting transactions into MySQL...")
    query = """
        INSERT INTO transactions (
            customer_id, merchant_id, bank_id, payment_mode_id, device_id, reason_id,
            transaction_amount, transaction_timestamp, transaction_status, previous_failed_transactions
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    batch_size = 1000
    total = len(transactions)
    for i in range(0, total, batch_size):
        batch = transactions[i : i + batch_size]
        cursor.executemany(query, batch)
        conn.commit()
        print(f"Inserted {min(i + batch_size, total)}/{total} transactions...")
        
    print("All transactions inserted successfully.")

def main():
    print(f"Connecting to MySQL database '{DB_NAME}' at {DB_HOST}...")
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cursor = conn.cursor()
        
        # Clear existing transactions to allow clean rerun
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0;")
        cursor.execute("TRUNCATE TABLE transactions;")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1;")
        conn.commit()
        print("Truncated existing transactions for a fresh seed.")
        
        # Generate and insert data
        customers, customer_onboarding, merchants, banks, payment_modes, reasons_dict, merchant_devices = fetch_master_data(cursor)
        
        if not customers or not merchants:
            print("Error: Master tables are empty! Please run seed_master_data.py first.")
            return
            
        tx_data = generate_transactions(
            customers, customer_onboarding, merchants, banks, payment_modes, reasons_dict, merchant_devices, 
            num_transactions=50000
        )
        
        insert_transactions_batch(conn, cursor, tx_data)
        
        cursor.close()
        conn.close()
        print("\n" + "="*60)
        print("SUCCESS: 50,000 Transactions generated and inserted successfully!")
        print("="*60 + "\n")
        
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please configure the correct password and credentials in the '.env' file.")
        print("Then run this script manually using: python scripts/generate_transactions.py")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
