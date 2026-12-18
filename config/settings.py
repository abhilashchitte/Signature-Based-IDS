import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "ids_logs.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
EVE_LOG_PATH = "/var/log/suricata/eve.json"
