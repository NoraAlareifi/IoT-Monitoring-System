"""
IoT Temperature & Humidity Monitoring System
Author: Nora Alareifi
Institution: Brunel University London — EE3638 Design For IoT
Year: 2025/2026

System: DHT11 Sensor → Raspberry Pi 4B → Flask Web Server → Live Mobile Dashboard
Features:
- Real-time sensor readings via web interface (refreshes every 5s)
- CSV data logging with timestamps
- Error handling for intermittent DHT11 sensor failures

Wiring:
  DHT11 Vcc  → Raspberry Pi Pin 2 (5V)
  DHT11 DATA → Raspberry Pi Pin 11 (GPIO17)
  DHT11 GND  → Raspberry Pi Pin 6 (GND)

Setup:
  sudo apt update
  sudo apt install python3-venv libgpiod2 -y
  python3 -m venv venv
  source venv/bin/activate
  pip install adafruit-circuitpython-dht flask matplotlib
"""

from flask import Flask
import board
import adafruit_dht
import csv
import os
from datetime import datetime

app = Flask(__name__)
sensor = adafruit_dht.DHT11(board.D17)

LOG_FILE = "sensor_log.csv"


def log_reading(temperature, humidity):
    """Log sensor reading to CSV file with timestamp."""
    file_exists = os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["time", "temperature", "humidity"])
        writer.writerow([
            datetime.now().strftime("%H:%M:%S"),
            temperature,
            humidity
        ])


@app.route("/")
def home():
    """Serve live sensor data as a web page."""
    try:
        temperature = sensor.temperature
        humidity = sensor.humidity
        log_reading(temperature, humidity)
    except RuntimeError:
        # DHT11 occasionally produces read errors due to timing sensitivity
        temperature = "Error"
        humidity = "Error"

    return f"""
    <html>
      <head>
        <title>IoT Sensor Dashboard</title>
        <meta http-equiv="refresh" content="5">
        <style>
          body {{ font-family: Arial, sans-serif; text-align: center; padding: 40px; background: #f0f4f8; }}
          h1 {{ color: #2c3e50; }}
          .card {{ background: white; border-radius: 12px; padding: 20px 40px;
                   display: inline-block; margin: 10px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }}
          .value {{ font-size: 2.5em; font-weight: bold; color: #2980b9; }}
          .label {{ color: #7f8c8d; font-size: 0.9em; }}
        </style>
      </head>
      <body>
        <h1>IoT Sensor Dashboard</h1>
        <div class="card">
          <div class="value">{temperature} °C</div>
          <div class="label">Temperature</div>
        </div>
        <div class="card">
          <div class="value">{humidity} %</div>
          <div class="label">Humidity</div>
        </div>
        <p style="color:#aaa; font-size:0.8em;">Auto-refreshes every 5 seconds</p>
      </body>
    </html>
    """


if __name__ == "__main__":
    print("Starting IoT Dashboard...")
    print(f"Access at: http://<Pi-IP>:5000")
    app.run(host="0.0.0.0", port=5000)
