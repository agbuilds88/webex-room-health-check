import json
from pathlib import Path

# Find the sample data file in the Data folder
DATA_FILE = Path(__file__).parent / "Data" / "sample_devices.json"

# Open the file and load the JSON into Python
with open(DATA_FILE) as f:
    data = json.load(f)

devices = data["items"]

print("Webex Room Health Check")
print("-" * 40)

# Check each device and print its status
for device in devices:
    name = device["displayName"]
    status = device["connectionStatus"]

    if status == "connected":
        label = "OK  "
    else:
        label = "FAIL"

    print(f"[{label}] {name} - {status}")