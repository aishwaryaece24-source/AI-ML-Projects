# Circuit Connections — ESP32 + MPU6050 + Buzzer + LED

## Wiring table

| Component | Pin | ESP32 connection |
|---|---|---|
| MPU6050 | VCC / VIN | 3V3 |
| MPU6050 | GND | GND |
| MPU6050 | SDA | GPIO 21 |
| MPU6050 | SCL | GPIO 22 |
| Active buzzer | + | GPIO 25 (use a suitable driver transistor if required by the buzzer current) |
| Active buzzer | - | GND |
| LED | Anode (+) | GPIO 2 through a 220–330 Ω resistor |
| LED | Cathode (-) | GND |

## Text wiring diagram

```text
             ESP32
       +----------------+
  3V3  |-------------------- MPU6050 VCC
  GND  |-------------------- MPU6050 GND
 GPIO21|-------------------- MPU6050 SDA
 GPIO22|-------------------- MPU6050 SCL
 GPIO25|----[driver]-------- Buzzer (+)
  GND  |-------------------- Buzzer (-)
  GPIO2|----[220-330 ohm]--- LED anode (+)
  GND  |-------------------- LED cathode (-)
       +----------------+
```

## Notes
- Use a 3.3 V-compatible MPU6050 breakout and connect all grounds together.
- If the buzzer draws more current than an ESP32 GPIO can safely supply, drive it through an NPN transistor or logic-level MOSFET with an appropriate base/gate resistor. Do not power a high-current buzzer directly from a GPIO.
- GPIO 2 may be connected to an onboard LED on some ESP32 boards; use an external LED on another free GPIO if needed and update `LED_PIN` in the sketch.
- Check the pin labels on your specific breakout board before powering it.

This is a prototype wiring reference, not a production safety design.
