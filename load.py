import sqlite3
import pandas as pd
import logging
import os

logging.basicConfig(filename='pipeline.log', level=logging.INFO)
DB_NAME = "user_data.db"

# ... (Keep imports)

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS users")
    
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT,
            city TEXT,
            zipcode TEXT,
            lat FLOAT,
            lng FLOAT,
            zone TEXT,
            premises_type TEXT,
            timezone TEXT,   -- <--- NEW COLUMN
            company_name TEXT,
            company_bs TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
    logging.info("Schema updated with Timezones.")

# ... (Keep save_to_db and save_rejected)



def save_to_db(df_valid):
    if df_valid.empty: return
    try:
        conn = sqlite3.connect(DB_NAME)
        df_valid.to_sql("users", conn, if_exists="append", index=False)
        conn.close()
        print(f"Success! Saved {len(df_valid)} rows to DB.")
    except Exception as e:
        print(f"DB Error: {e}")

def save_rejected(df_rejected):
    if df_rejected.empty: return
    filename = "rejected_records.csv"
    header_mode = not os.path.exists(filename)
    df_rejected.to_csv(filename, mode='a', header=header_mode, index=False)

if __name__ == "__main__":
    from extract import fetch_users
    from transform import process_data
    
    init_db()
    raw = fetch_users()
    df_v, df_r = process_data(raw)
    save_to_db(df_v)
    save_rejected(df_r)


