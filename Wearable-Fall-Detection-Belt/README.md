# Wearable Fall Detection Belt for Elderly People

## Overview
A wearable safety prototype designed to detect sudden falls and alert nearby people. The belt uses an ESP32 microcontroller and an MPU6050 motion sensor to monitor movement and identify possible fall-like events.

## Hardware
- ESP32 development board
- MPU6050 accelerometer and gyroscope
- Buzzer for local alert
- LED status indicator
- Wearable belt/enclosure
- Jumper wires and suitable power supply

## Working Principle
1. The MPU6050 measures acceleration and angular velocity.
2. The ESP32 reads and processes the sensor values.
3. A fall-detection rule checks for sudden movement and orientation changes.
4. When a possible fall is detected, the buzzer and LED provide an alert.

## Key Features
- Wearable, compact prototype
- Real-time motion sensing
- Local buzzer and LED alert
- Intended to support elderly-care safety

## Current Repository Status
This folder currently documents the project concept, components, and working principle. The original source code, circuit diagram, and measured test results have not yet been added. Add the actual implementation files before presenting this as a fully reproducible project.

## Future Improvements
- Add a cancel button to reduce false alarms
- Add SMS or caregiver notifications using a communication module
- Log sensor readings and evaluate detection accuracy
- Test with safe, controlled movements; never test falls by deliberately falling

## Disclaimer
This is an academic prototype and is not a certified medical or emergency-response device.
