# Wearable Fall Detection Belt for Elderly People

## Overview
A wearable safety prototype designed to detect sudden falls and alert nearby people. The belt uses an ESP32 microcontroller and an MPU6050 motion sensor to monitor movement and identify possible fall-like events.

## Hardware
- ESP32 development board
- MPU6050 accelerometer and gyroscope
- Active buzzer for local alert
- LED status indicator
- Wearable belt/enclosure
- Jumper wires and suitable power supply

## Working Principle
1. The MPU6050 measures acceleration.
2. The ESP32 calculates acceleration magnitude.
3. The prototype looks for a low-acceleration interval followed by a high-impact reading within a short time window.
4. When this pattern is detected, the buzzer and LED alert nearby people.

## Project Files
- `src/fall_detection.ino` — ESP32 Arduino sketch.
- `circuit-diagram.md` — wiring table and connection diagram.

## Software Setup
1. Install the Arduino IDE and the ESP32 board support package.
2. Install the **Adafruit MPU6050** and **Adafruit Unified Sensor** libraries from the Arduino Library Manager.
3. Connect the MPU6050 to ESP32 using the wiring in `circuit-diagram.md`.
4. Open `src/fall_detection.ino`, select your ESP32 board and port, then upload.
5. Open Serial Monitor at 115200 baud to view acceleration readings and detection messages.

## Detection Logic
The example uses configurable thresholds for a low-acceleration event followed by a high-impact event. These are starting values only; tune them through safe, controlled testing for the actual mounting position and sensor.

## Limitations and Safety
- This is an educational prototype, not a certified medical or emergency-response device.
- The simple threshold method can produce false alarms or miss falls; it must not be relied on as the sole means of protection.
- The sketch has not been verified on the user's physical hardware. Confirm wiring, component compatibility, and alert operation before demonstrations.
- Never test the system by deliberately falling. Use safe, controlled motion tests.

## Future Improvements
- Add a cancel button to reduce nuisance alerts.
- Add caregiver notifications using a suitable communication module.
- Record sensor data and evaluate sensitivity, specificity, and false-alarm rate.
- Improve detection with orientation, gyroscope features, and a validated dataset.
