import os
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

def make_markdown_table(headers, rows):
    """Generate a clean GFM markdown table from headers and rows."""
    if not rows:
        return "*No data returned*"
    
    col_widths = [len(str(h)) for h in headers]
    for r in rows:
        for idx, val in enumerate(r):
            v_str = str(val if val is not None else 'NULL')
            col_widths[idx] = max(col_widths[idx], len(v_str))
            
    header_line = "| " + " | ".join(str(h).ljust(col_widths[i]) for i, h in enumerate(headers)) + " |"
    separator_line = "| " + " | ".join("-" * col_widths[i] for i in range(len(headers))) + " |"
    
    data_lines = []
    for r in rows:
        r_str = []
        for i, val in enumerate(r):
            v_str = str(val if val is not None else 'NULL')
            r_str.append(v_str.ljust(col_widths[i]))
        data_lines.append("| " + " | ".join(r_str) + " |")
        
    return "\n".join([header_line, separator_line] + data_lines)

def get_queries(file_path):
    """Parse sql queries with titles from SQL file."""
    with open(file_path, 'r') as f:
        content = f.read()
        
    # Split content by the Query marker
    raw_blocks = content.split('-- Query ')
    queries_list = []
    
    for block in raw_blocks[1:]:
        if not block.strip() or block.strip().startswith('='):
            continue
        
        lines = block.split('\n')
        # Extract title and description
        title_line = lines[0].strip()
        query_lines = []
        desc_lines = []
        
        is_query = False
        for line in lines[1:]:
            line_strip = line.strip()
            if line_strip.startswith('-- Purpose:'):
                desc_lines.append(line_strip.replace('-- Purpose:', '').strip())
            elif line_strip.startswith('--') or not line_strip:
                continue
            else:
                query_lines.append(line)
                
        query_sql = "\n".join(query_lines).strip()
        if query_sql:
            queries_list.append({
                'number': title_line.split(':')[0],
                'title': title_line,
                'purpose': " ".join(desc_lines),
                'sql': query_sql
            })
            
    return queries_list

def main():
    queries_file = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'sql', 'analytics_queries.sql')
    if not os.path.exists(queries_file):
        print(f"Error: {queries_file} not found!")
        return

    queries = get_queries(queries_file)
    print(f"Parsed {len(queries)} analytical queries from file.")
    
    report_lines = []
    report_lines.append("# SQL Analytics Report")
    report_lines.append("### Pine Labs Transaction Failure Prediction System")
    report_lines.append(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    report_lines.append("This report presents the execution results of the advanced SQL analytics queries against the MySQL database. These queries demonstrate standard analytics techniques, business impact evaluations, and window functions used in FinTech data analysis.\n")
    
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME
        )
        cursor = conn.cursor()
        
        for q in queries:
            print(f"Executing Query {q['number']}: {q['title']}...")
            report_lines.append(f"## {q['title']}")
            if q['purpose']:
                report_lines.append(f"**Purpose**: {q['purpose']}\n")
            
            report_lines.append("```sql\n" + q['sql'] + "\n```\n")
            
            try:
                cursor.execute(q['sql'])
                if cursor.description:
                    headers = [desc[0] for desc in cursor.description]
                    rows = cursor.fetchall()
                    md_table = make_markdown_table(headers, rows)
                    report_lines.append("### Query Output:\n")
                    report_lines.append(md_table + "\n")
                else:
                    conn.commit()
                    report_lines.append("### Query Output:\n*Query executed successfully (no results returned)*\n")
            except mysql.connector.Error as q_err:
                report_lines.append(f"### Error Running Query:\n`{q_err}`\n")
                print(f"Error running query {q['number']}: {q_err}")
                
            report_lines.append("---\n")
            
        cursor.close()
        conn.close()
        
        # Write to reports/eda_report.md
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports')
        os.makedirs(reports_dir, exist_ok=True)
        report_file = os.path.join(reports_dir, 'eda_report.md')
        
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write("\n".join(report_lines))
            
        print(f"\nSUCCESS: EDA report generated successfully at: {report_file}\n")
        
    except mysql.connector.Error as err:
        print("\n" + "="*60)
        print("DATABASE CONNECTION ERROR:")
        print(err)
        print("="*60)
        print("Please configure the correct password and credentials in the '.env' file.")
        print("Then run this script manually using: python scripts/run_analytics.py")
        print("="*60 + "\n")

if __name__ == '__main__':
    main()
