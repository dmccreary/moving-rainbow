# Lab 04: Test the NeoPixel Ring
# Filename: 04-test-neopixel.py
# Version: 1.0.0
#
# Fills the ring with red, green, blue and white, then moves one white dot
# around the ring and prints each pixel number. Look for a pixel that stays
# dark or shows the wrong color.
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 04: Test the NeoPixel Ring (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BRIGHTNESS = config.BRIGHTNESS

FILL_DELAY = 1           # seconds each color fills the ring - change me!
DOT_DELAY = 0.1          # seconds the dot stays on each pixel - change me!

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

level = int(255 * BRIGHTNESS)
off = (0, 0, 0)
white = (level, level, level)
colors = (
    ("red", (level, 0, 0)),
    ("green", (0, level, 0)),
    ("blue", (0, 0, level)),
    ("white", white),
)

while True:
    for name, color in colors:
        print("The whole ring should be", name)
        strip.fill(color)
        strip.write()
        sleep(FILL_DELAY)

    print("Now one white dot goes around the ring")
    for i in range(NUMBER_PIXELS):
        print("pixel", i)
        strip.fill(off)
        strip[i] = white
        strip.write()
        sleep(DOT_DELAY)
