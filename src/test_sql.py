import os
import sqlite3
import pandas as pd

def run_sql_tests():
    db_path = ":memory:"
    csv_path = os.path.join("data", "cleaned", "BankChurners_cleaned.csv")
    queries_path = os.path.join("sql", "analysis_queries.sql")
    
    print("Initializing test database in memory...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    print(f"Loading cleaned dataset from {csv_path} into pandas...")
    df = pd.read_csv(csv_path)
    
    print("Loading data into 'bank_churners' SQLite table...")
    df.to_sql("bank_churners", conn, if_exists="replace", index=False)
    print("Table 'bank_churners' populated successfully!")
    
    # Read queries from file
    with open(queries_path, 'r') as f:
        sql_content = f.read()
        
    # Split queries by double dash comments
    query_blocks = sql_content.split("-- ====================================================")
    
    # Run each block
    executed_count = 0
    for block in query_blocks:
        block = block.strip()
        if not block:
            continue
            
        # Get query name/description from the first lines
        lines = block.split('\n')
        description = lines[0].replace('--', '').strip()
        
        # Get the actual SQL statements (exclude comments)
        sql_lines = [line for line in lines if not line.strip().startswith('--')]
        sql_statement = '\n'.join(sql_lines).strip()
        
        if not sql_statement:
            continue
            
        executed_count += 1
        print(f"\n--- Running: {description} (Query #{executed_count}) ---")
        try:
            res_df = pd.read_sql_query(sql_statement, conn)
            # Display results formatted
            print(res_df.to_string(index=False))
        except Exception as e:
            print(f"ERROR executing query: {description}")
            print(f"Statement: {sql_statement}")
            print(f"Exception: {e}")
            raise e
            
    print(f"\nAll {executed_count} queries parsed and verified successfully against in-memory SQLite database!")
    conn.close()

if __name__ == "__main__":
    run_sql_tests()
