# Lab 04: Blink the Strips
# Filename: 04-blink-strips.py
# Version: 1.0.0
#
# The two rows take turns: row 1 blinks red, then row 2 blinks blue.
# Pixel 0 of each row is green, so you can see which end of the row
# the pixel numbers start from.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 04: Blink the Strips (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_STRIP_1_PIN = config.NEOPIXEL_STRIP_1_PIN
NEOPIXEL_STRIP_2_PIN = config.NEOPIXEL_STRIP_2_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BRIGHTNESS = config.BRIGHTNESS

DELAY = 0.5              # seconds each row stays lit - change me!

strip1 = NeoPixel(Pin(NEOPIXEL_STRIP_1_PIN), NUMBER_PIXELS)
strip2 = NeoPixel(Pin(NEOPIXEL_STRIP_2_PIN), NUMBER_PIXELS)

level = int(255 * BRIGHTNESS)
red = (level, 0, 0)
green = (0, level, 0)
blue = (0, 0, level)
off = (0, 0, 0)

# light one row in a color, with a green marker on pixel 0
def light_row(strip, color):
    strip.fill(color)
    strip[0] = green
    strip.write()

# turn every pixel in one row off
def clear_row(strip):
    strip.fill(off)
    strip.write()

while True:
    light_row(strip1, red)
    clear_row(strip2)
    sleep(DELAY)

    clear_row(strip1)
    light_row(strip2, blue)
    sleep(DELAY)
