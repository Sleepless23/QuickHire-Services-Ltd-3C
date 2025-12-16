import json
import os
from datetime import datetime

employees = []
DATA_FILE = "employees_data.json"

def save_data():
    """Save employees data to JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(employees, file, default=str, indent=4)

def load_data():
    """Load employees data from JSON file."""
    global employees
    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r") as file:
        employees = json.load(file)

    # Convert datetime strings back to datetime objects
    for emp in employees:
        for log in emp.get("TimeLogs", []):
            log["clock_in"] = datetime.fromisoformat(log["clock_in"])
            if "clock_out" in log and log["clock_out"]:
                log["clock_out"] = datetime.fromisoformat(log["clock_out"])