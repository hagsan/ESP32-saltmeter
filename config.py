"""
Configuration values for Wi-Fi, Gmail SMTP, and sensor thresholds.

Fill in your real credentials before deploying to the ESP32.
"""

# Wi-Fi credentials
WIFI_SSID = "WIFI_SSID"
WIFI_PASSWORD = "WIFI PASSWORD"

# Gmail SMTP credentials (use an app password, not your main password)
GMAIL_USER = "FROM EMAIL ADDRESS"
GMAIL_APP_PASSWORD = "EMAIL PASSWORD"

# Recipient for alerts
ALERT_TO = "TO EMAIL ADDRESS"

# Distance threshold in centimeters; send an alert when distance is greater
# than this value (meaning the salt level is low).
DISTANCE_THRESHOLD_CM = 30

# GPIO pins for the HC-SR04 sensor
TRIG_PIN = 5
ECHO_PIN = 18

# GPIO pin for maintenance mode (hold LOW at boot to enter maintenance mode)
# GPIO 0 is typically the BOOT button on ESP32 DevKit boards
MAINTENANCE_PIN = 4

# Debug mode: if True, send an email on every measurement (success or failure)
DEBUG_MODE = False