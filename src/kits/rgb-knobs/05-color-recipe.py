# Lab 05: Color Recipe
# Filename: 05-color-recipe.py
# Version: 1.0.0
#
# Shows how much of each color is in the mix. Pixels 0-2 are a red bar,
# pixels 3-5 a green bar, pixels 6-8 a blue bar and pixels 9-11 show the
# three colors mixed together.

from machine import ADC, Pin
from neopixel import NeoPixel
from utime import sleep
import config

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_POT_PIN = config.RED_POT_PIN
GREEN_POT_PIN = config.GREEN_POT_PIN
BLUE_POT_PIN = config.BLUE_POT_PIN
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
red_knob = ADC(RED_POT_PIN)
green_knob = ADC(GREEN_POT_PIN)
blue_knob = ADC(BLUE_POT_PIN)

# read a knob and return a number from 0 to 255
def read_knob(knob):
    # average several readings so the number does not jitter
    total = 0
    for i in range(16):
        total += knob.read_u16()
    raw = total // 16            # 0 to 65535
    # knobs rarely reach the very ends, so trim a little off each side
    level = (raw - 800) * 255 // 63900
    return max(0, min(255, level))

# dim a color by BRIGHTNESS to stay within what USB can power
def dim(color):
    return (int(color[0] * BRIGHTNESS), int(color[1] * BRIGHTNESS), int(color[2] * BRIGHTNESS))

BAR = NUMBER_PIXELS // 4    # number of pixels in each bar

# light a bar of pixels to show a level from 0 to 255
def draw_bar(first, level, color):
    amount = level * BAR / 255       # for example 1.5 means one and a half pixels
    for i in range(BAR):
        part = max(0, min(1, amount - i))
        strip[first + i] = dim((color[0] * part, color[1] * part, color[2] * part))

while True:
    r = read_knob(red_knob)
    g = read_knob(green_knob)
    b = read_knob(blue_knob)
    draw_bar(0, r, (255, 0, 0))
    draw_bar(BAR, g, (0, 255, 0))
    draw_bar(BAR * 2, b, (0, 0, 255))
    for i in range(BAR * 3, NUMBER_PIXELS):
        strip[i] = dim((r, g, b))
    strip.write()
    sleep(0.05)
