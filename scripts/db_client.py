import os
import sys
import mysql.connector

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

DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', 3306))
DB_USER = os.getenv('DB_USER', 'root')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')
DB_NAME = os.getenv('DB_NAME', 'finpay_analytics')

def connect(use_db=True):
    return mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME if use_db else None
    )

def execute_query(query_str):
    conn = connect(use_db=True)
    cursor = conn.cursor()
    try:
        cursor.execute(query_str)
        if cursor.description:
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
            from tabulate import tabulate
            print(tabulate(rows, headers=columns, tablefmt='grid'))
        else:
            conn.commit()
            print(f"Query OK, {cursor.rowcount} rows affected.")
    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        cursor.close()
        conn.close()

def execute_file(file_path):
    conn = connect(use_db=False)
    cursor = conn.cursor()
    try:
        with open(file_path, 'r') as f:
            sql_content = f.read()
        
        # Simple parser for SQL statements separated by semicolons
        # ignores comments and blank lines
        queries = []
        current_query = []
        for line in sql_content.split('\n'):
            line_clean = line.strip()
            if not line_clean or line_clean.startswith('--') or line_clean.startswith('/*'):
                continue
            current_query.append(line)
            if line_clean.endswith(';'):
                queries.append("\n".join(current_query))
                current_query = []
                
        for idx, q in enumerate(queries):
            q_strip = q.strip()
            if q_strip:
                print(f"[{idx+1}/{len(queries)}] Executing statement...")
                cursor.execute(q_strip)
                if cursor.description:
                    columns = [col[0] for col in cursor.description]
                    rows = cursor.fetchall()
                    from tabulate import tabulate
                    print(tabulate(rows, headers=columns, tablefmt='grid'))
        conn.commit()
        print("File executed successfully.")
    except Exception as e:
        print(f"Error executing file: {e}")
    finally:
        cursor.close()
        conn.close()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python db_client.py \"SQL QUERY\" OR python db_client.py -f path/to/file.sql")
        sys.exit(1)
        
    # check for tabulate dependency
    try:
        import tabulate
    except ImportError:
        print("Installing 'tabulate' library for table formatting...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "tabulate"])
        from tabulate import tabulate

    if sys.argv[1] == '-f':
        if len(sys.argv) < 3:
            print("Please specify SQL file path.")
            sys.exit(1)
        execute_file(sys.argv[2])
    else:
        execute_query(sys.argv[1])
