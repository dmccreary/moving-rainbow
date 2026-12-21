# Lab 06: Color Mixer
# Filename: 06-color-mixer.py
# Version: 1.0.0
#
# Tests the buttons and the ring together. Hold the red, green or blue
# button to fill the ring with that color. Hold two or three buttons to mix
# their colors: red and green make yellow! The mode button lights the top
# pixel white.
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 06: Color Mixer (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_BUTTON_PIN = config.RED_BUTTON_PIN
GREEN_BUTTON_PIN = config.GREEN_BUTTON_PIN
BLUE_BUTTON_PIN = config.BLUE_BUTTON_PIN
MODE_BUTTON_PIN = config.MODE_BUTTON_PIN
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
red_button = Pin(RED_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
green_button = Pin(GREEN_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
blue_button = Pin(BLUE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
mode_button = Pin(MODE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

level = int(255 * BRIGHTNESS)

# the name of each mix, looked up by which buttons are held (red, green, blue)
mix_names = {
    (0, 0, 0): "off",
    (1, 0, 0): "red",
    (0, 1, 0): "green",
    (0, 0, 1): "blue",
    (1, 1, 0): "yellow",
    (0, 1, 1): "cyan",
    (1, 0, 1): "magenta",
    (1, 1, 1): "white",
}

last_held = (0, 0, 0)
while True:
    # a press reads 0, so 1 - value is 1 when the button is held
    held = (1 - red_button.value(), 1 - green_button.value(), 1 - blue_button.value())
    if held != last_held:
        print(mix_names[held])
        last_held = held

    strip.fill((held[0] * level, held[1] * level, held[2] * level))
    if mode_button.value() == 0:
        strip[TOP_PIXEL] = (level, level, level)
    strip.write()
    sleep(0.02)
