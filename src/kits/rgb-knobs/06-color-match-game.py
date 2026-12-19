# Lab 06: Color Match Game
# Filename: 06-color-match-game.py
# Version: 1.0.0
#
# The first half of the pixels shows a secret color. Turn the knobs until the
# second half matches it. When you are close enough, the pixels flash and a
# new color appears.

from machine import ADC, Pin
from neopixel import NeoPixel
from utime import sleep
from urandom import choice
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

HALF = NUMBER_PIXELS // 2
CLOSE_ENOUGH = 40            # how far off each knob may be (0 to 255)
LEVELS = (0, 128, 255)       # the secret color is built from these

def new_target():
    while True:
        target = (choice(LEVELS), choice(LEVELS), choice(LEVELS))
        if target != (0, 0, 0):      # all off is not a color
            return target

target = new_target()

while True:
    mix = (read_knob(red_knob), read_knob(green_knob), read_knob(blue_knob))
    for i in range(NUMBER_PIXELS):
        strip[i] = dim(target if i < HALF else mix)
    strip.write()

    if all(abs(mix[c] - target[c]) <= CLOSE_ENOUGH for c in range(3)):
        print('You matched', target, 'with', mix)
        sleep(1)
        for flash in range(4):
            strip.fill((0, 0, 0))
            strip.write()
            sleep(0.2)
            strip.fill(dim(target))
            strip.write()
            sleep(0.2)
        old_target = target
        while target == old_target:
            target = new_target()

    sleep(0.05)
