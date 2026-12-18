import sqlite3
import os
from config.settings import DB_PATH, SCHEMA_PATH

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    with open(SCHEMA_PATH, 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def log_alert_to_db(alert_data):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO alerts (timestamp, rule_id, threat_name, source_ip, severity, details)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        alert_data['timestamp'],
        alert_data['rule_id'],
        alert_data['threat_name'],
        alert_data['source_ip'],
        alert_data['severity'],
        alert_data['details']
    ))
    conn.commit()
    conn.close()
