import json

from database.db import log_alert_to_db


class AlertManager:
    def __init__(self):
        print("[+] Suricata Alert Manager initialized")

    def process_event(self, event):
        """
        Process Suricata EVE JSON events.
        Only actual Suricata alert events are stored in the database.
        """

        # Ignore non-alert events such as DNS, flow and stats.
        if event.get("event_type") != "alert":
            return None

        alert = event.get("alert")

        if not alert:
            return None

        # Map Suricata severity to existing dashboard categories.
        severity_mapping = {
            1: "HIGH",
            2: "MEDIUM",
            3: "LOW"
        }

        severity_number = alert.get("severity", 3)

        try:
            severity_number = int(severity_number)
        except (ValueError, TypeError):
            severity_number = 3

        severity = severity_mapping.get(severity_number, "LOW")

        # Build an alert using the existing database structure.
        alert_data = {
            "timestamp": event.get("timestamp", "Unknown"),
            "rule_id": str(alert.get("signature_id", "Unknown")),
            "threat_name": alert.get("signature", "Unknown alert"),
            "source_ip": event.get("src_ip", "unknown"),
            "severity": severity,
            "details": json.dumps({
                "category": alert.get("category"),
                "source_ip": event.get("src_ip"),
                "destination_ip": event.get("dest_ip"),
                "source_port": event.get("src_port"),
                "destination_port": event.get("dest_port"),
                "protocol": event.get("proto"),
                "signature": alert.get("signature"),
                "action": alert.get("action")
            })
        }

        # Store the alert in the existing SQLite database.
        log_alert_to_db(alert_data)

        print(
            f"[ALERT] {alert_data['threat_name']} "
            f"| Severity: {severity} "
            f"| Source: {alert_data['source_ip']}"
        )

        return alert_data
