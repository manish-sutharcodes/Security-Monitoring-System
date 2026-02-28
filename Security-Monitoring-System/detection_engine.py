import os
import json
import random
from collections import defaultdict
from datetime import datetime
def analyze_logs():
    alerts = []
    failed_attempts = {}
    log_file = "logs/activity.log"

    if not os.path.exists(log_file):
        return alerts

    with open(log_file, "r") as f:
        for line in f:
            log = json.loads(line.strip())

            if log["action"] == "login_failed":
                ip = log["ip"]

                if ip not in failed_attempts:
                    failed_attempts[ip] = {
                        "count": 0,
                        "last_time": log["timestamp"]
                    }

                failed_attempts[ip]["count"] += 1
                failed_attempts[ip]["last_time"] = log["timestamp"]

    for ip, data in failed_attempts.items():
        count = data["count"]

        if count >= 5:
            severity = "High"
            event = "Brute Force Attack"
        elif count >= 3:
            severity = "Medium"
            event = "Multiple Failed Login"
        else:
            severity = "Low"
            event = "Failed Login Attempt"

        alerts.append({
            "id": str(hash(ip + data["last_time"])),
            "timestamp": data["last_time"],
            "ip": ip,
            "event": event,
            "severity": severity,
            "status": "Open"
        })

    return alerts

    import random
    from datetime import datetime

def generate_fake_attack():
    attacks = [
        ("192.168.1.10", "login_failed"),
        ("192.168.1.15", "login_failed"),
        ("10.0.0.5", "login_failed"),
        ("172.16.0.8", "login_failed")
    ]

    ip, action = random.choice(attacks)

    log_entry = {
        "timestamp": str(datetime.now()),
        "ip": ip,
        "action": action
    }

    with open("logs/activity.log", "a") as f:
        f.write(json.dumps(log_entry) + "\n")