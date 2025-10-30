# reader.py
import serial
import json
import csv
import time
from datetime import datetime
import os

SERIAL_PORT = "/dev/ttyACM0"  # Cambia a /dev/ttyUSB0 si usas otro adaptador
BAUD_RATE = 115200
CSV_FILE = "data.csv"

def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "temperature", "humidity"])

def main():
    ensure_csv()
    print(f"Reading from {SERIAL_PORT} at {BAUD_RATE} baud...")
    with serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=5) as ser:
        while True:
            line = ser.readline().decode("utf-8").strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                if "temperature" in data and "humidity" in data:
                    timestamp = datetime.now().isoformat()
                    row = [timestamp, data["temperature"], data["humidity"]]
                    with open(CSV_FILE, "a", newline="") as f:
                        csv.writer(f).writerow(row)
                    print(f"{timestamp} -> {data}")
                else:
                    print("Invalid data:", data)
            except json.JSONDecodeError:
                print("Invalid JSON:", line)
            time.sleep(0.1)

if __name__ == "__main__":
    main()
