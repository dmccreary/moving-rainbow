# Lab 02: Test the NeoPixel Ring
# Filename: 02-test-neopixel.py
# Version: 1.1.0
#
# First a white dot goes around once, then each quarter of the ring takes
# the color of the button next to it: red top left, green top right,
# blue bottom right and yellow bottom left.
#
# If the colors are beside the wrong buttons, change TOP_PIXEL in config.py
# and run this again. Adding 6 turns the colors one button clockwise.
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

VERSION = "1.1.0"
print("02-test-neopixel.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

# position 0 is 12 o'clock and the positions count clockwise
QUARTERS = (
    ("green", (0, 255, 0), 0),       # top right
    ("blue", (0, 0, 255), 6),        # bottom right
    ("yellow", (255, 170, 0), 12),   # bottom left
    ("red", (255, 0, 0), 18),        # top left
)


def dim(color):
    return tuple(int(part * BRIGHTNESS) for part in color)


print("A white dot goes around, starting at the top")
for position in range(NUMBER_PIXELS):
    strip.fill((0, 0, 0))
    strip[(TOP_PIXEL + position) % NUMBER_PIXELS] = dim((255, 255, 255))
    strip.write()
    sleep(0.08)

for name, color, start in QUARTERS:
    print(name)
    for position in range(start, start + NUMBER_PIXELS // 4):
        strip[(TOP_PIXEL + position) % NUMBER_PIXELS] = dim(color)
    strip.write()
    sleep(0.5)

print("All four colors should be next to their buttons")
