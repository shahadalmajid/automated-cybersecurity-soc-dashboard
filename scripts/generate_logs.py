import pandas as pd
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

events = [
    ("Normal Traffic", "Low", "Allowed"),
    ("Failed Login", "Medium", "Denied"),
    ("Brute Force", "High", "Blocked"),
    ("Port Scan", "High", "Blocked"),
    ("Suspicious Traffic", "High", "Flagged"),
    ("Malware Detected", "Critical", "Blocked"),
    ("Firewall Block", "Medium", "Blocked")
]

logs = []

for i in range(10000):

    event, severity, action = random.choices(
        events,
        weights=[55, 20, 5, 5, 5, 2, 8]
    )[0]

    logs.append({
        "Event_ID": i + 1,
        "Timestamp": datetime.now() - timedelta(
            minutes=random.randint(0, 43200)
        ),
        "Source_IP": f"192.0.2.{random.randint(1, 254)}",
        "Destination_IP": f"10.0.0.{random.randint(1, 50)}",
        "Event_Type": event,
        "Severity": severity,
        "Action": action,
        "Protocol": random.choice(["TCP", "UDP", "ICMP"]),
        "Device": random.choice([
            "Firewall-01",
            "Server-01",
            "Server-02",
            "Router-01",
            "Workstation-01"
        ])
    })

df = pd.DataFrame(logs)

output = Path(__file__).resolve().parents[1] / "data" / "security_logs.csv"

df.to_csv(output, index=False)

print("SUCCESS: 10000 security logs generated.")
print(f"File saved to: {output}")
print(df.head())