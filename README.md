# IoT DHT11 Monitor

This project uses an Arduino UNO and a DHT11 sensor to measure temperature and humidity.
Data is sent via serial to a Raspberry Pi, which stores it in a CSV file and displays a real-time dashboard with Streamlit.

## Hardware
- Arduino UNO
- DHT11 sensor (3-pin version)
- Raspberry Pi

## Connections
DHT11 VCC → 5V  
DHT11 DATA → D2  
DHT11 GND → GND

## Usage
1. Upload `arduino/dht11_monitor.ino` to the Arduino.
2. Connect Arduino to Raspberry Pi via USB.
3. On the Pi:
```bash
python3 raspberry/reader.py
