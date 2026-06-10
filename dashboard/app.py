from flask import Flask, render_template, jsonify, request
import csv
import os
import pandas as pd
from datetime import datetime

app = Flask(__name__)
CSV_FILE = os.path.join(os.path.dirname(__file__), "bin_data.csv")

# Allow dashboard to receive data from simulator
latest_data = {
    "distance": 0,
    "fill_percent": 0,
    "status": "Empty",
    "alert": "NO"
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/update', methods=['POST'])
def update():
    """Endpoint for simulator to push data."""
    global latest_data
    data = request.get_json()
    if data:
        latest_data = data
        # Also append to CSV
        file_exists = os.path.isfile(CSV_FILE)
        with open(CSV_FILE, mode='a', newline='') as f:
            writer = csv.writer(f)
            if not file_exists:
                writer.writerow(["timestamp", "distance_cm", "fill_percent", "status", "alert"])
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                data.get("distance"),
                data.get("fill_percent"),
                data.get("status"),
                data.get("alert")
            ])
    return jsonify({"success": True})

@app.route('/data/latest')
def get_latest():
    return jsonify(latest_data)

@app.route('/data/history')
def get_history():
    """Return last 50 rows from CSV for chart."""
    try:
        df = pd.read_csv(CSV_FILE)
        # Return last 50 records
        df = df.tail(50).to_dict(orient='records')
        return jsonify(df)
    except Exception as e:
        return jsonify([])

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)