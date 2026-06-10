# Smart Waste Management & Bin Level Detection System

IoT project that measures fill level of waste bins using ultrasonic sensor and sends data to a cloud/web dashboard for real‑time monitoring and alerts.

## Problem Statement
Traditional waste collection follows fixed routes, leading to half‑empty bin pickups and overflowing bins. This system enables **dynamic collection based on actual fill levels**, reducing cost and environmental impact.

## Components Used
- ESP32 Microcontroller
- HC-SR04 Ultrasonic Sensor
- LEDs (Green, Yellow, Red) + Buzzer
- 16x2 I2C LCD (optional)
- Python Flask Dashboard + Plotly charts

## Architecture
![Architecture](images/architecture.png)
1. Sensor measures distance to waste.
2. Fill % = ((bin_height - distance)/bin_height)*100.
3. Data sent to cloud or local Flask server.
4. Dashboard shows live gauge, time‑series chart, and alerts.

## Features
- Real‑time fill level monitoring
- Visual (LED) & audible (buzzer) local alerts
- Web dashboard with gauge and historical chart
- CSV data logging
- PDF report generation
- Works with hardware or completely virtual simulation

## Setup & Execution

### Hardware
1. Upload `arduino_code/smart_bin.ino` to ESP32.
2. Wire components as per `circuit_diagram/` schematic.
3. Update Wi‑Fi credentials and ThingSpeak API keys.

### Simulation (No hardware)
1. `cd python_simulation`
2. `pip install -r requirements.txt`
3. `python simulate.py` – generates CSV & sends to dashboard.

### Dashboard
1. `cd dashboard`
2. `pip install -r requirements.txt`
3. `python app.py`
4. Open `http://localhost:5000`

## Sample Output
- **CSV Log**: `timestamp, distance_cm, fill_percent, status, alert`
- **Dashboard**: Shows gauge, status, and fill history chart.

## Screenshots
- Circuit Diagram
- Dashboard UI
- Simulation Output
- CSV Log Sample

## Future Improvements
- Solar powered bins
- GPS integration for route optimisation
- Mobile app notifications
- Multiple bins on single dashboard with MQTT

## Author
HRIDOY BISWAS 
