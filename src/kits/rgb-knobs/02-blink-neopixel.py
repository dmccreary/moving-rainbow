# Lab 02: Blink a NeoPixel
# Filename: 02-blink-neopixel.py
# Version: 1.0.0
#
# Blinks the first pixel, strip[0], in red.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS

BLINK_DELAY = 0.5        # seconds the pixel stays on or off - change me!

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
strip.fill((0, 0, 0))    # turn every pixel off first

while True:
    strip[0] = (40, 0, 0)    # red, green, blue
    strip.write()
    sleep(BLINK_DELAY)
    strip[0] = (0, 0, 0)     # off
    strip.write()
    sleep(BLINK_DELAY)
