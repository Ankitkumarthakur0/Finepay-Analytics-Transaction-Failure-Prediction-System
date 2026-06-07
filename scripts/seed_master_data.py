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

def generate_master_sql():
    sql_lines = []
    sql_lines.append("-- ====================================================================")
    sql_lines.append("-- Seed Master Data: finpay_analytics")
    sql_lines.append("-- Generated via scripts/seed_master_data.py")
    sql_lines.append("-- ====================================================================\n")
    sql_lines.append("USE finpay_analytics;\n")

    # 1. Seed Cities
    cities = [
        # (city_name, city_tier, state)
        ('Mumbai', 'Tier 1', 'Maharashtra'),
        ('Delhi', 'Tier 1', 'Delhi'),
        ('Bengaluru', 'Tier 1', 'Karnataka'),
        ('Hyderabad', 'Tier 1', 'Telangana'),
        ('Chennai', 'Tier 1', 'Tamil Nadu'),
        ('Kolkata', 'Tier 1', 'West Bengal'),
        ('Pune', 'Tier 1', 'Maharashtra'),
        ('Ahmedabad', 'Tier 2', 'Gujarat'),
        ('Surat', 'Tier 2', 'Gujarat'),
        ('Jaipur', 'Tier 2', 'Rajasthan'),
        ('Lucknow', 'Tier 2', 'Uttar Pradesh'),
        ('Nagpur', 'Tier 2', 'Maharashtra'),
        ('Indore', 'Tier 2', 'Madhya Pradesh'),
        ('Thane', 'Tier 2', 'Maharashtra'),
        ('Kanpur', 'Tier 3', 'Uttar Pradesh'),
        ('Patna', 'Tier 3', 'Bihar')
    ]
    sql_lines.append("-- Seeding city_master")
    sql_lines.append("INSERT INTO city_master (city_name, city_tier, state) VALUES")
    city_vals = [f"('{c[0]}', '{c[1]}', '{c[2]}')" for c in cities]
    sql_lines.append(",\n".join(city_vals) + ";\n")

    # 2. Seed Banks
    banks = [
        ('SBI', 'Public'),
        ('HDFC', 'Private'),
        ('ICICI', 'Private'),
        ('Axis', 'Private'),
        ('Kotak', 'Private'),
        ('PNB', 'Public'),
        ('BOB', 'Public'),
        ('IndusInd', 'Private'),
        ('Yes Bank', 'Private'),
        ('Federal Bank', 'Private')
    ]
    sql_lines.append("-- Seeding banks")
    sql_lines.append("INSERT INTO banks (bank_name, bank_type) VALUES")
    bank_vals = [f"('{b[0]}', '{b[1]}')" for b in banks]
    sql_lines.append(",\n".join(bank_vals) + ";\n")

    # 3. Seed Payment Modes
    payment_modes = ['UPI', 'Card', 'Wallet', 'Net Banking']
    sql_lines.append("-- Seeding payment_modes")
    sql_lines.append("INSERT INTO payment_modes (payment_mode_name) VALUES")
    pm_vals = [f"('{pm}')" for pm in payment_modes]
    sql_lines.append(",\n".join(pm_vals) + ";\n")

    # 4. Seed Failure Reasons
    failure_reasons = [
        'Timeout',
        'Bank Server Down',
        'Wrong PIN',
        'Insufficient Balance',
        'Network Error',
        'Fraud Block',
        'System Downtime',
        'Card Expired',
        'Limit Exceeded',
        'Invalid CVV'
    ]
    sql_lines.append("-- Seeding failure_reasons")
    sql_lines.append("INSERT INTO failure_reasons (reason_name) VALUES")
    fr_vals = [f"('{fr}')" for fr in failure_reasons]
    sql_lines.append(",\n".join(fr_vals) + ";\n")

    # 5. Seed Merchants (100 merchants - exactly 20 per category for perfect balance)
    categories = ['Grocery', 'Electronics', 'Restaurant', 'Pharmacy', 'Fashion']
    brand_names = {
        'Grocery': ['Reliance Smart', 'D-Mart', 'Big Bazaar', 'More Retail', 'Spencers'],
        'Electronics': ['Croma', 'Reliance Digital', 'Vijay Sales', 'Sangeetha Mobiles', 'Poorvika'],
        'Restaurant': ['Burger King', 'Domino\'s', 'Pizza Hut', 'Haldiram\'s', 'Barbeque Nation'],
        'Pharmacy': ['Apollo Pharmacy', 'Medplus', 'Netmeds', 'Wellness Forever', '1mg Store'],
        'Fashion': ['Zudio', 'Max Fashion', 'Westside', 'Trends', 'Pantaloons']
    }

    sql_lines.append("-- Seeding merchants")
    sql_lines.append("INSERT INTO merchants (merchant_name, merchant_category, city_id, merchant_tenure_months) VALUES")
    merchant_vals = []
    
    # Track merchants list to link devices
    random.seed(42)  # For reproducibility of seed script
    
    # Create exactly 20 merchants for each of the 5 categories
    categories_balanced = ['Grocery'] * 20 + ['Electronics'] * 20 + ['Restaurant'] * 20 + ['Pharmacy'] * 20 + ['Fashion'] * 20
    random.shuffle(categories_balanced)
    
    for idx in range(1, 101):
        cat = categories_balanced[idx - 1]
        brand = random.choice(brand_names[cat])
        city_id = random.randint(1, len(cities))
        tenure = random.randint(1, 60)
        merchant_name = f"{brand} {idx}"
        merchant_name_esc = merchant_name.replace("'", "''")
        merchant_vals.append(f"('{merchant_name_esc}', '{cat}', {city_id}, {tenure})")
    
    sql_lines.append(",\n".join(merchant_vals) + ";\n")

    # 6. Seed Customers (1,000 customers with gender-name consistency and balanced age distribution)
    female_first_names = [
        'Priya', 'Sneha', 'Sunita', 'Pooja', 'Anjali', 'Neha', 'Kavita', 'Jyoti', 'Ritu', 'Shalini',
        'Kiran', 'Geeta', 'Ananya', 'Divya', 'Meera', 'Riya', 'Asha', 'Deepa', 'Swati', 'Kajal',
        'Kriti', 'Payal', 'Preeti', 'Simran', 'Tanvi', 'Sakshi', 'Aditi', 'Roshni', 'Poonam', 'Nisha'
    ]
    male_first_names = [
        'Amit', 'Rahul', 'Rajesh', 'Suresh', 'Anil', 'Vikram', 'Deepak', 'Rohit', 'Sandeep', 'Ajay',
        'Manish', 'Karan', 'Vivek', 'Sanjay', 'Vijay', 'Aarav', 'Arjun', 'Aditya', 'Rohan', 'Gaurav',
        'Abhishek', 'Sumit', 'Vikash', 'Nitin', 'Alok', 'Mohit', 'Pankaj', 'Varun', 'Raman', 'Mayank'
    ]
    other_first_names = ['Kiran', 'Sunny', 'Bobby', 'Lucky', 'Preet', 'Robin', 'Joy', 'Sam']
    
    last_names = ['Sharma', 'Kumar', 'Gupta', 'Patel', 'Singh', 'Reddy', 'Verma', 'Joshi', 'Mehta', 'Nair', 
                  'Rao', 'Prasad', 'Mishra', 'Das', 'Choudhury', 'Sen', 'Bhat', 'Gowda', 'Pillai', 'Iyer',
                  'Kapoor', 'Chatterjee', 'Dubey', 'Naidu', 'Shetty', 'Saxena', 'Trivedi', 'Jha', 'Menon', 'Venkatesh']

    sql_lines.append("-- Seeding customers")
    
    customer_inserts = []
    # Controlled onboarding range from 2020-01-01 to 2025-12-31 (Strictly in the past)
    start_date = datetime.date(2020, 1, 1)
    end_date = datetime.date(2025, 12, 31)
    date_range = (end_date - start_date).days

    for c_idx in range(1000):
        gender = random.choices(['Male', 'Female', 'Other'], weights=[0.51, 0.47, 0.02])[0]
        
        # Gender-Name Consistency Check
        if gender == 'Female':
            first_name = random.choice(female_first_names)
        elif gender == 'Male':
            first_name = random.choice(male_first_names)
        else:
            first_name = random.choice(other_first_names)
            
        name = f"{first_name} {random.choice(last_names)}"
        
        # Balanced Age Distribution (avoiding bounds clipping/repetition)
        age_bracket = random.choices(
            ['18-25', '26-35', '36-45', '46-60', '61-75'],
            weights=[0.25, 0.35, 0.20, 0.15, 0.05]
        )[0]
        if age_bracket == '18-25':
            age = random.randint(18, 25)
        elif age_bracket == '26-35':
            age = random.randint(26, 35)
        elif age_bracket == '36-45':
            age = random.randint(36, 45)
        elif age_bracket == '46-60':
            age = random.randint(46, 60)
        else:
            age = random.randint(61, 75)
            
        # Distribute city_id with Tier 1 higher weights
        city_id = random.choices(
            population=list(range(1, len(cities) + 1)),
            weights=[10, 10, 10, 8, 8, 8, 8, 5, 5, 5, 5, 4, 4, 4, 3, 3]
        )[0]
        since_days = random.randint(0, date_range)
        since_date = start_date + datetime.timedelta(days=since_days)
        customer_inserts.append(f"('{name}', {age}, '{gender}', {city_id}, '{since_date}')")

    # Group customer inserts into batches of 200 for clean SQL output
    for i in range(0, len(customer_inserts), 200):
        batch = customer_inserts[i:i+200]
        sql_lines.append("INSERT INTO customers (customer_name, age, gender, city_id, customer_since) VALUES")
        sql_lines.append(",\n".join(batch) + ";\n")

    # 7. Seed Devices (500 devices mapped to 100 merchants)
    sql_lines.append("-- Seeding devices")
    device_vals = []
    
    # We want exactly 500 devices distributed across 100 merchants.
    # On average, 5 devices per merchant. Let's assign 5 devices to each merchant to make it exactly 500,
    # or distribute randomly but sum to 500. Let's make it exactly 5 per merchant for a clean even distribution.
    device_types = ['Android POS', 'Smart POS', 'Traditional POS']
    network_strengths = ['Good', 'Average', 'Poor']
    
    dev_count = 1
    for m_id in range(1, 101):
        for _ in range(5):
            dev_type = random.choices(device_types, weights=[0.40, 0.40, 0.20])[0]
            # Android POS has better network hardware, Traditional has slightly poorer on average
            if dev_type == 'Traditional POS':
                net_strength = random.choices(network_strengths, weights=[0.40, 0.40, 0.20])[0]
            else:
                net_strength = random.choices(network_strengths, weights=[0.70, 0.20, 0.10])[0]
            
            # Installation date: within last 3 years
            inst_days = random.randint(0, 1000)
            inst_date = datetime.date.today() - datetime.timedelta(days=inst_days)
            device_vals.append(f"({m_id}, '{dev_type}', '{net_strength}', '{inst_date}')")
            dev_count += 1
            
    # Group device inserts in batches of 100
    for i in range(0, len(device_vals), 100):
        batch = device_vals[i:i+100]
        sql_lines.append("INSERT INTO devices (merchant_id, device_type, network_strength, installation_date) VALUES")
        sql_lines.append(",\n".join(batch) + ";\n")

    # Save to sql/seed_master_data.sql
    sql_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'sql')
    os.makedirs(sql_dir, exist_ok=True)
    sql_file = os.path.join(sql_dir, 'seed_master_data.sql')
    with open(sql_file, 'w') as f:
        f.write("\n".join(sql_lines))
    print(f"Master data SQL script saved to: {sql_file}")

def run_sql_script(conn, cursor, file_path):
    print(f"Running script: {file_path}")
    with open(file_path, 'r') as f:
        sql_content = f.read()
    
    # Split queries by semicolon (making sure not to split within quotes or comments if possible,
    # but for simple schemas splitting by semicolon is fine if we strip comments)
    queries = []
    current_query = []
    for line in sql_content.split('\n'):
        line_clean = line.strip()
        if not line_clean or line_clean.startswith('--'):
            continue
        current_query.append(line)
        if line_clean.endswith(';'):
            queries.append("\n".join(current_query))
            current_query = []
            
    for q in queries:
        q_strip = q.strip()
        if q_strip:
            cursor.execute(q_strip)

def main():
    # 1. Generate the master SQL file
    generate_master_sql()

    # 2. Execute on MySQL
    print(f"Connecting to MySQL at {DB_HOST}:{DB_PORT} as {DB_USER}...")
    try:
        # Connect to server (without DB name first, because it might not exist yet)
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = conn.cursor()
        
        # Run schema creation
        schema_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'sql', 'schema.sql')
        if os.path.exists(schema_path):
            run_sql_script(conn, cursor, schema_path)
            conn.commit()
            print("Database and schema created successfully.")
        else:
            print("schema.sql not found! Please make sure it is generated first.")
            return

        # Run master seeding
        seed_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'sql', 'seed_master_data.sql')
        run_sql_script(conn, cursor, seed_path)
        conn.commit()
        print("Master data seeded successfully in MySQL database.")
        
        cursor.close()
        conn.close()
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please configure the correct password and credentials in the '.env' file.")
        print("Then run this script manually using: python scripts/seed_master_data.py")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
