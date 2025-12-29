# ESP32 Salt Level Monitor (MicroPython)

This application is to use in combination with a water softener using salt bricks. Monitor salt height with an HC-SR04 on ESP32 and email when the level is low.

## Wiring
- HC-SR04 VCC → 5V, GND → GND
- Trigger → GPIO5
- Echo → GPIO18 through a voltage divider to 3.3V (e.g., 10kΩ + 15kΩ)

## Setup
1) Edit `config.py` with your Wi-Fi SSID/password, Gmail address, Gmail app password, and alert recipient. Adjust `DISTANCE_THRESHOLD_CM` if needed.
2) Copy `main.py`, `config.py`, `wifi.py`, `ultrasonic.py`, and `mailer.py` to the ESP32 (e.g., with `mpremote cp` or Thonny).
3) Reset or run `main.py` on the board.

## Behavior
- Connects to Wi-Fi, samples distance (median of multiple pulses), and prints readings.
- Sends an email when distance exceeds the threshold (salt low) and then debounces; repeats every few hours while still low.
- Clears the alert state once the distance falls back under the threshold.

