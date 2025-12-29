"""
HC-SR04 distance helper for MicroPython.
"""

from machine import Pin, time_pulse_us
import time


class UltrasonicSensor:
    def __init__(self, trig_pin: int, echo_pin: int, timeout_us: int = 30000):
        self.trig = Pin(trig_pin, Pin.OUT)
        self.echo = Pin(echo_pin, Pin.IN)
        self.timeout_us = timeout_us
        self.trig.value(0)
        time.sleep_ms(2)

    def _pulse(self) -> int:
        # Send 10us trigger pulse
        self.trig.value(0)
        time.sleep_us(2)
        self.trig.value(1)
        time.sleep_us(10)
        self.trig.value(0)
        # Measure echo high time
        duration = time_pulse_us(self.echo, 1, self.timeout_us)
        return duration

    def measure_cm(self, samples: int = 5) -> float | None:
        """
        Return median distance in cm, or None if measurement fails.
        """
        readings = []
        for _ in range(samples):
            duration = self._pulse()
            if duration <= 0:  # timeout or invalid
                continue
            distance = (duration / 2) * 0.0343  # sound speed 343 m/s
            readings.append(distance)
            time.sleep_ms(50)

        if not readings:
            return None

        readings.sort()
        mid = len(readings) // 2
        return readings[mid]

