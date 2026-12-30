import sqlite3
#define a function to establish connection, creates a cursor, ensures a table is created 
# commit changes and close connection after operations
from datetime import datetime
#use this to timestamp the scan date

def init_db(db_path="data/security_logs.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS failed_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        user TEXT,
        ip_address TEXT
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS flagged_ips (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip_address TEXT,
        attempt_count INTEGER,
        scan_date TEXT 
        )
        """)
    conn.commit()
    conn.close()
def save_failed_event(events, db_path="data/security_logs.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    for timestamp, user, ip in events:
        cursor.execute("""
        INSERT INTO failed_events (timestamp, user, ip_address)
        VALUES (?, ?, ?)""", (timestamp,user,ip))
    conn.commit()
    conn.close()
def save_flagged_ip(flagged_ips, db_path="data/security_logs.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    scan_date = datetime.now().strftime("%Y-%m-%d")
    for ip, attempt_count in flagged_ips.items():
        cursor.execute("""
        INSERT INTO flagged_ips (ip_address, attempt_count, scan_date)
        VALUES (?, ?, ?)""", (ip, attempt_count, scan_date))
    conn.commit()
    conn.close()
