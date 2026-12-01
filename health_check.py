import csv
import json
from datetime import datetime
from pathlib import Path

# Where things live
PROJECT = Path(__file__).parent
DATA_FILE = PROJECT / "Data" / "sample_devices.json"
REPORTS_FOLDER = PROJECT / "reports"

# Read the device list
with open(DATA_FILE) as f:
    data = json.load(f)

devices = data["items"]

print("Webex Room Health Check")
print("-" * 40)

# Check each device, print it, and remember the result
results = []

for device in devices:
    name = device["displayName"]
    status = device["connectionStatus"]

    if status == "connected":
        label = "OK"
    else:
        label = "FAIL"

    print(f"[{label:<4}] {name} - {status}")

    results.append({
        "room": name,
        "product": device["product"],
        "status": status,
        "result": label,
    })

# Save the results to a CSV file with today's date and time
REPORTS_FOLDER.mkdir(exist_ok=True)
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
report_file = REPORTS_FOLDER / f"health_report_{timestamp}.csv"

with open(report_file, "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["room", "product", "status", "result"])
    writer.writeheader()
    writer.writerows(results)

print(f"\nReport saved: {report_file.name}")

# Count how many rooms failed
fail_count = 0

for room in results:
    if room["result"] == "FAIL":
        fail_count = fail_count + 1

print(f"Summary: {fail_count} of {len(results)} rooms need attention")