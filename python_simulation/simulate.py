"""
Smart Waste Bin Simulator
- Generates distance readings as if a bin is slowly filling
- Calculates fill percentage
- Logs to CSV
- Sends data to local Flask dashboard (optional)
"""
import time
import random
import csv
import os
from datetime import datetime
import requests  # optional, for sending to dashboard API

# Configuration
BIN_HEIGHT_CM = 50.0          # total bin height
SIMULATION_MODE = "fill"      # "fill" = gradually increases, "random" = random levels
UPDATE_INTERVAL = 5           # seconds between readings
CSV_FILE = "bin_data.csv"
DASHBOARD_URL = "http://127.0.0.1:5000/update"  # your Flask endpoint

# Initial fill level (simulate starting empty)
current_fill_cm = 2.0  # waste height from bottom

def simulate_distance(fill_cm):
    """Convert waste height to distance from sensor (top of bin)."""
    distance = BIN_HEIGHT_CM - fill_cm
    # Add small noise
    distance += random.uniform(-1.0, 1.0)
    return max(0.0, min(BIN_HEIGHT_CM, distance))

def get_fill_percent(distance):
    return round(((BIN_HEIGHT_CM - distance) / BIN_HEIGHT_CM) * 100, 2)

def get_status(fill_percent):
    if fill_percent <= 30:
        return "Empty"
    elif fill_percent <= 75:
        return "Half Full"
    else:
        return "Full"

def log_to_csv(timestamp, distance, fill_percent, status, alert):
    file_exists = os.path.isfile(CSV_FILE)
    with open(CSV_FILE, mode='a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "distance_cm", "fill_percent", "status", "alert"])
        writer.writerow([timestamp, round(distance,2), fill_percent, status, alert])

def send_to_dashboard(distance, fill_percent, status, alert):
    """Send data to Flask dashboard (if running)."""
    try:
        payload = {
            "distance": round(distance,2),
            "fill_percent": fill_percent,
            "status": status,
            "alert": alert
        }
        requests.post(DASHBOARD_URL, json=payload, timeout=2)
    except:
        pass  # Dashboard not running, ignore

def main():
    global current_fill_cm
    print("Smart Waste Bin Simulator started...")
    print(f"Logging to {CSV_FILE}")
    
    while True:
        # Simulate filling process
        if SIMULATION_MODE == "fill":
            # Increase waste height by 1-3 cm each step (simulates bin filling)
            current_fill_cm += random.uniform(1.0, 3.0)
            if current_fill_cm > BIN_HEIGHT_CM:
                print("Bin is now completely full. Resetting to empty for next cycle.")
                current_fill_cm = 2.0  # simulate emptying
        else:
            # Random fill level
            current_fill_cm = random.uniform(0, BIN_HEIGHT_CM)
        
        distance = simulate_distance(current_fill_cm)
        fill_percent = get_fill_percent(distance)
        status = get_status(fill_percent)
        alert = "YES" if fill_percent > 80 else "NO"
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_to_csv(timestamp, distance, fill_percent, status, alert)
        send_to_dashboard(distance, fill_percent, status, alert)
        
        print(f"[{timestamp}] Dist: {distance:.1f}cm | Fill: {fill_percent}% | {status} | Alert: {alert}")
        
        time.sleep(UPDATE_INTERVAL)

if __name__ == "__main__":
    main()