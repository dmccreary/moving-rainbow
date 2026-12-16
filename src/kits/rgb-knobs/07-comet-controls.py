# Lab 07: Comet Controls
# Filename: 07-comet-controls.py
# Version: 1.0.0
#
# A comet goes around the pixels. The red knob sets its color, the green
# knob sets its speed and the blue knob sets the length of its tail.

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

def wheel(pos):
    # Input a value 0 to 255 to get a color value.
    # The colors are a transition r - g - b - back to r.
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)

head = 0

while True:
    color = wheel(read_knob(red_knob))
    delay = 0.3 - read_knob(green_knob) * 0.28 / 255          # 0.3 to 0.02 seconds
    tail = 1 + read_knob(blue_knob) * (NUMBER_PIXELS - 2) // 255

    strip.fill((0, 0, 0))
    for t in range(tail):
        amount = (1 - t / tail) ** 2
        strip[(head - t) % NUMBER_PIXELS] = dim((color[0] * amount, color[1] * amount, color[2] * amount))
    strip.write()
    head = (head + 1) % NUMBER_PIXELS
    sleep(delay)
