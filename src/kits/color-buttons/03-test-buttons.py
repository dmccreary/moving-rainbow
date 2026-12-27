# Lab 03: Test the Buttons
# Filename: 03-test-buttons.py
# Version: 1.1.0
#
# Hold a button. The quarter of the ring next to it lights up in its
# color, and the Shell prints the color's name.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

VERSION = "1.1.0"
print("03-test-buttons.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

# name, button pin, color, first position of its quarter of the ring
BUTTONS = [
    (name, Pin(pin, Pin.IN, Pin.PULL_UP), color, start)
    for name, pin, color, start in (
        ("red", config.RED_BUTTON_PIN, (255, 0, 0), 18),
        ("green", config.GREEN_BUTTON_PIN, (0, 255, 0), 0),
        ("blue", config.BLUE_BUTTON_PIN, (0, 0, 255), 6),
        ("yellow", config.YELLOW_BUTTON_PIN, (255, 170, 0), 12),
    )
]

print("Press the buttons")
last = []
while True:
    strip.fill((0, 0, 0))
    now = []
    for name, button, color, start in BUTTONS:
        if button.value() == 0:
            now.append(name)
            for position in range(start, start + NUMBER_PIXELS // 4):
                strip[(TOP_PIXEL + position) % NUMBER_PIXELS] = tuple(
                    int(part * BRIGHTNESS) for part in color)
    strip.write()
    if now != last:
        print("held:", ", ".join(now) if now else "nothing")
        last = now
    sleep(0.03)
