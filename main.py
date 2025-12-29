import machine  # type: ignore
import esp32    # type: ignore
import time

import config
import mailer
import ultrasonic
import wifi


# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------
SAMPLE_DELAY_S = 60 * 60 * 24          # deep sleep interval


# ---------------------------------------------------------------------
# Wi-Fi
# ---------------------------------------------------------------------
def ensure_wifi():
    if wifi.connect(config.WIFI_SSID, config.WIFI_PASSWORD):
        cfg = wifi.ifconfig()
        if cfg:
            print("Wi-Fi connected, IP:", cfg[0])
        return True
    print("Wi-Fi connection failed")
    return False

# ---------------------------------------------------------------------
# Alerts
# ---------------------------------------------------------------------
def send_low_level_alert(distance_cm: float):
    subject = "Salt level low"
    body = "Distance measured: {:.1f} cm (threshold {} cm)".format(
        distance_cm, config.DISTANCE_THRESHOLD_CM
    )
    mailer.send_email(
        config.GMAIL_USER,
        config.GMAIL_APP_PASSWORD,
        config.ALERT_TO,
        subject,
        body,
    )
    print("Alert sent")


def send_debug_measurement_email(distance_cm):
    """
    Send an email for every measurement when config.DEBUG_MODE is True.
    distance_cm may be None if the reading failed.
    """
    if distance_cm is None:
        subject = "Salt measurement debug - no reading"
        body = "Sensor reported no valid distance reading."
    else:
        subject = "Salt measurement debug"
        body = "Distance measured: {:.1f} cm (threshold {} cm)".format(
            distance_cm, config.DISTANCE_THRESHOLD_CM
        )

    mailer.send_email(
        config.GMAIL_USER,
        config.GMAIL_APP_PASSWORD,
        config.ALERT_TO,
        subject,
        body,
    )
    print("Debug measurement email sent")


# ---------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------
def main():
    # -------- Normal operation --------
    if not ensure_wifi():
        print("Wi-Fi failed")

    sensor = ultrasonic.UltrasonicSensor(
        config.TRIG_PIN,
        config.ECHO_PIN
    )

    distance = sensor.measure_cm()

    # Debug email on every measurement if enabled
    if getattr(config, "DEBUG_MODE", False):
        try:
            send_debug_measurement_email(distance)
        except Exception as exc:
            print("Failed to send debug measurement email:", exc)

    if distance is None:
        print("No reading")

    else:
        print("Distance: {:.1f} cm".format(distance))
        if distance > config.DISTANCE_THRESHOLD_CM:
            try:
                send_low_level_alert(distance)
            except Exception as exc:
                print("Failed to send alert:", exc)

    print("Preparing for deep sleep (touch GPIO4 to wake)")

    machine.deepsleep(SAMPLE_DELAY_S * 1000)


# ---------------------------------------------------------------------
if __name__ == "__main__":
    main()
