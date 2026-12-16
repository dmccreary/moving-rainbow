# Lab 04: Color Mixer
# Filename: 04-color-mixer.py
# Version: 1.0.0
#
# Turn the three knobs to mix any color. All 12 pixels show the mix, and the
# Thonny shell prints the (red, green, blue) numbers.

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

last_color = None

while True:
    color = (read_knob(red_knob), read_knob(green_knob), read_knob(blue_knob))
    strip.fill(dim(color))
    strip.write()
    if color != last_color:
        print('color =', color)
        last_color = color
    sleep(0.05)
