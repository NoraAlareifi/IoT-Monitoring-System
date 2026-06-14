# IoT Temperature & Humidity Monitoring System

**Brunel University London — EE3638 Design For IoT 2025/2026**  
**Author:** Nora Alareifi

## Overview
An end-to-end IoT system that reads temperature and humidity from a DHT11 sensor via Raspberry Pi 4B and serves live data over a local network through a Flask web dashboard. Includes CSV data logging and matplotlib visualisation.

## System Pipeline
```
DHT11 Sensor → GPIO17 → Raspberry Pi 4B → Flask Web Server → Mobile/Laptop Dashboard
                                         ↓
                                   CSV Data Log → matplotlib Plot
```

## Features
- **Live dashboard** — accessible on any device on the same WiFi, refreshes every 5 seconds
- **CSV logging** — timestamped temperature and humidity records
- **Data visualisation** — time-series plot via `plot.py`
- **Error handling** — graceful recovery from DHT11 sensor read failures

## Hardware
| Component | Detail |
|-----------|--------|
| Microcontroller | Raspberry Pi 4B |
| Sensor | DHT11 (temp: 0-50°C ±2°C, humidity: 20-80% ±5%) |
| Connection | GPIO17 (Pin 11) |

## Wiring
| DHT11 Pin | Raspberry Pi Pin |
|-----------|-----------------|
| Vcc | Pin 2 (5V) |
| DATA | Pin 11 (GPIO17) |
| GND | Pin 6 (GND) |

## Setup
```bash
sudo apt update
sudo apt install python3-venv libgpiod2 -y
python3 -m venv venv
source venv/bin/activate
pip install adafruit-circuitpython-dht flask matplotlib
```

## Usage
```bash
# Start the live dashboard
python project.py

# Visualise logged data
python plot.py
```
Access the dashboard at `http://<Pi-IP>:5000` from any device on the same network.

## Tech Stack
Python · Flask · Raspberry Pi · GPIO · adafruit-circuitpython · matplotlib
