# Lab 05: Find the Top Pixel
# Filename: 05-find-top-pixel.py
# Version: 1.0.0
#
# Use the buttons to move the white dot to the top of the ring. The program
# prints the line to put in config.py.
#
#   Green button: move the dot forward one pixel
#   Red button:   move the dot back one pixel
#
# The blue pixel is the next pixel number. It should be on the clockwise
# side of the white dot. If it is not, your ring's numbers run the other way.
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 05: Find the Top Pixel (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_BUTTON_PIN = config.RED_BUTTON_PIN
GREEN_BUTTON_PIN = config.GREEN_BUTTON_PIN
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
red_button = Pin(RED_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
green_button = Pin(GREEN_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

level = int(255 * BRIGHTNESS)
white = (level, level, level)
dim_blue = (0, 0, level // 2)

# light the top pixel white and the next one blue, and print the setting
def show(top):
    strip.fill((0, 0, 0))
    strip[top] = white
    strip[(top + 1) % NUMBER_PIXELS] = dim_blue
    strip.write()
    print("TOP_PIXEL =", top)

print("Move the white dot to the top. Green = forward, red = back.")
top = TOP_PIXEL
show(top)

last_red = 1
last_green = 1
while True:
    red_now = red_button.value()
    green_now = green_button.value()
    # move only at the moment a button goes down
    if green_now == 0 and last_green == 1:
        top = (top + 1) % NUMBER_PIXELS     # % goes back to 0 after the last pixel
        show(top)
    if red_now == 0 and last_red == 1:
        top = (top - 1) % NUMBER_PIXELS     # % goes to the last pixel from 0
        show(top)
    last_red = red_now
    last_green = green_now
    sleep(0.02)
