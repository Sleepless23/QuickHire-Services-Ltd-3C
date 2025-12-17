import json
from datetime import datetime
import os

# hr pin for corrections
HR_PIN = "1234"

# ensure exports and db folder exists
os.makedirs("exports", exist_ok=True)
os.makedirs("db", exist_ok=True)


def load_json(file_name):
    """
    Safely load JSON file.

    - Returns [] if file does not exist.
    - Returns [] if file is empty or invalid JSON instead of crashing.
    """
    try:
        if not os.path.exists(file_name):
            # Ensure parent folder exists for future writes
            os.makedirs(os.path.dirname(file_name), exist_ok=True)
            return []

        with open(file_name, "r") as f:
            raw = f.read().strip()
            if not raw:
                return []
            try:
                return json.loads(raw)
            except json.JSONDecodeError:
                # Corrupted / partially written file – fail gracefully
                print(f"Warning: {file_name} contains invalid JSON; ignoring its contents.")
                return []
    except OSError as exc:
        # I/O error – fail gracefully and log to console
        print(f"Error reading {file_name}: {exc}")
        return []


def save_json(file_name, data):
    """
    Safely save JSON file.

    - Ensures parent directory exists.
    - Catches and reports I/O errors instead of crashing.
    """
    try:
        os.makedirs(os.path.dirname(file_name), exist_ok=True)
        with open(file_name, "w") as f:
            json.dump(data, f, indent=4)
    except OSError as exc:
        print(f"Error writing {file_name}: {exc}")


def current_time():
    """Get current timestamp string in a consistent format."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def parse_time(timestr):
    """Parse timestamp string to datetime."""
    return datetime.strptime(timestr, "%Y-%m-%d %H:%M:%S")


def input_int(prompt):
    """Validate integer input for CLI usage."""
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Invalid input! Please enter a number.")
            continue
        if val.lstrip("-").isdigit():
            return int(val)
        print("Invalid input! Please enter a number.")


def input_pos_int(prompt):
    """Validate non-negative integer."""
    while True:
        v = input_int(prompt)
        if v >= 0:
            return v
        print("Please enter zero or a positive number.")


def input_float(prompt):
    """Validate float input."""
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Invalid input! Please enter a number.")
            continue
        try:
            return float(val)
        except ValueError:
            print("Invalid input! Please enter a number.")


def input_str(prompt):
    """Validate non-empty string."""
    while True:
        val = input(prompt).strip()
        if val == "":
            print("Invalid input! Cannot be empty.")
            continue
        return val