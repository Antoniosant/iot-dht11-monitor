/*
  dht11_monitor.ino
  -----------------
  Reads temperature and humidity from a DHT11 sensor (3-pin version)
  and sends the data as JSON via Serial to Raspberry Pi.

  Connections (DHT11 3-pin module):
  VCC  -> 5V
  DATA -> D2
  GND  -> GND
*/

#include <DHT.h>

#define DHTPIN 2      // Data pin
#define DHTTYPE DHT11 // Sensor type

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();
  delay(2000);
}

void loop() {
  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature(); // Celsius

  // Handle failed readings
  if (isnan(humidity) || isnan(temperature)) {
    Serial.println("{\"error\": \"Sensor read failed\"}");
  } else {
    Serial.print("{\"temperature\": ");
    Serial.print(temperature, 2);
    Serial.print(", \"humidity\": ");
    Serial.print(humidity, 2);
    Serial.println("}");
  }

  delay(2000); // 2 seconds between readings
}
