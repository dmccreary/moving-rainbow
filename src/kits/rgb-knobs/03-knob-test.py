# Lab 03: Knob Test
# Filename: 03-knob-test.py
# Version: 1.0.0
#
# Prints the value of each knob and lights pixel 0 red, pixel 1 green and
# pixel 2 blue. Each knob sets how bright its own pixel is.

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

while True:
    r = read_knob(red_knob)
    g = read_knob(green_knob)
    b = read_knob(blue_knob)
    print('red', r, 'green', g, 'blue', b)
    strip[0] = dim((r, 0, 0))
    strip[1] = dim((0, g, 0))
    strip[2] = dim((0, 0, b))
    strip.write()
    sleep(0.1)
