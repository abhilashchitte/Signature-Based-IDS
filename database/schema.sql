CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    rule_id TEXT NOT NULL,
    threat_name TEXT NOT NULL,
    source_ip TEXT NOT NULL,
    severity TEXT NOT NULL,
    details TEXT
);
