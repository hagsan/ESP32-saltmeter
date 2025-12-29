"""
Simple Wi-Fi helper for ESP32 running MicroPython.
"""

import network
import time


def connect(ssid: str, password: str, *, attempts: int = 10, delay_s: int = 2) -> bool:
    """
    Connect to Wi-Fi, retrying a few times. Returns True on success.

    Occasionally the ESP32 Wi-Fi driver can be in a "connecting" state already,
    and calling connect()/config again will raise an OSError like:

        E wifi:sta is connecting, cannot set config

    To cope with this we:
      - reuse a single WLAN instance
      - explicitly disconnect before each attempt
      - catch OSError around connect() and retry
    """
    wlan = network.WLAN(network.STA_IF)

    # Make sure the interface is up
    if not wlan.active():
        wlan.active(True)

    # Already connected
    if wlan.isconnected():
        return True

    for attempt in range(attempts):
        # Try to bring the STA back to a clean state before connecting again.
        try:
            # Not all ports implement disconnect(), so be tolerant.
            if hasattr(wlan, "disconnect"):
                wlan.disconnect()
        except OSError:
            # Ignore and continue; we'll still try to connect below.
            pass

        try:
            wlan.connect(ssid, password)
        except OSError as exc:
            # Internal state error (e.g. "sta is connecting, cannot set config").
            # Give the driver a moment to settle, then retry.
            print("Wi-Fi connect error:", exc)
            time.sleep(1)
            continue

        # Wait up to delay_s seconds, checking every 200 ms.
        steps = int(delay_s * 5)
        for _ in range(steps):
            if wlan.isconnected():
                return True
            time.sleep(0.2)

        # If we get here, this attempt failed; loop to retry.

    return wlan.isconnected()


def ifconfig():
    """Return current network config, or None if not connected."""
    wlan = network.WLAN(network.STA_IF)
    return wlan.ifconfig() if wlan.isconnected() else None

