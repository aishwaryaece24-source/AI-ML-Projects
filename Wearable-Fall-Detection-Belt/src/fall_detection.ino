#include <Wire.h>
#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>

Adafruit_MPU6050 mpu;

const int BUZZER_PIN = 25;
const int LED_PIN = 2;

const float FREE_FALL_THRESHOLD_G = 0.5;
const float IMPACT_THRESHOLD_G = 2.5;
const unsigned long IMPACT_WINDOW_MS = 1200;
const unsigned long ALERT_DURATION_MS = 5000;
const unsigned long COOLDOWN_MS = 3000;

bool freeFallSeen = false;
bool alertActive = false;
unsigned long freeFallTime = 0;
unsigned long alertStartTime = 0;
unsigned long lastAlertTime = 0;

void startAlert(unsigned long now) {
  alertActive = true;
  alertStartTime = now;
  lastAlertTime = now;
  digitalWrite(BUZZER_PIN, HIGH);
  digitalWrite(LED_PIN, HIGH);
  Serial.println("Possible fall detected!");
}

void setup() {
  Serial.begin(115200);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW);
  digitalWrite(LED_PIN, LOW);

  Wire.begin(21, 22);

  if (!mpu.begin()) {
    Serial.println("MPU6050 not found. Check wiring.");
    while (true) {
      digitalWrite(LED_PIN, !digitalRead(LED_PIN));
      delay(250);
    }
  }

  mpu.setAccelerometerRange(MPU6050_RANGE_8_G);
  mpu.setGyroRange(MPU6050_RANGE_500_DEG);
  mpu.setFilterBandwidth(MPU6050_BAND_21_HZ);

  Serial.println("Wearable Fall Detection Belt ready.");
}

void loop() {
  const unsigned long now = millis();

  sensors_event_t accel, gyro, temperature;
  mpu.getEvent(&accel, &gyro, &temperature);

  const float ax = accel.acceleration.x / 9.80665;
  const float ay = accel.acceleration.y / 9.80665;
  const float az = accel.acceleration.z / 9.80665;
  const float magnitudeG = sqrt(ax * ax + ay * ay + az * az);

  Serial.print("Acceleration magnitude (g): ");
  Serial.println(magnitudeG, 2);

  if (!alertActive && (now - lastAlertTime >= COOLDOWN_MS)) {
    if (magnitudeG < FREE_FALL_THRESHOLD_G) {
      freeFallSeen = true;
      freeFallTime = now;
    }

    if (freeFallSeen) {
      if (magnitudeG > IMPACT_THRESHOLD_G &&
          now - freeFallTime <= IMPACT_WINDOW_MS) {
        startAlert(now);
        freeFallSeen = false;
      } else if (now - freeFallTime > IMPACT_WINDOW_MS) {
        freeFallSeen = false;
      }
    }
  }

  if (alertActive && now - alertStartTime >= ALERT_DURATION_MS) {
    alertActive = false;
    digitalWrite(BUZZER_PIN, LOW);
    digitalWrite(LED_PIN, LOW);
    Serial.println("Alert ended.");
  }

  delay(20);
}
