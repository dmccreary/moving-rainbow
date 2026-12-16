# Demo Program: Probe the Hardware (not a numbered lab)
# Filename: probe.py
# Version: 1.0.0
#
# Finds out how your kit is wired.
#
# 1. Look at the pixels. Pixel 0 should be red, pixel 1 green, pixel 2 blue
#    and the last pixel white. This checks the color order and the count.
# 2. Turn ONE knob at a time all the way clockwise. The Thonny shell shows
#    which GPIO pin moved and whether its number went up or down.

from machine import ADC, Pin
from neopixel import NeoPixel
from utime import sleep
import config

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS

ADC_PINS = (26, 27, 28)   # the only pins on the Pico that can read a knob
MOVED = 2000              # a change this big means a knob was turned

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
strip.fill((0, 0, 0))
strip[0] = (40, 0, 0)
strip[1] = (0, 40, 0)
strip[2] = (0, 0, 40)
strip[NUMBER_PIXELS - 1] = (25, 25, 25)
strip.write()

knobs = [ADC(pin) for pin in ADC_PINS]

# average several readings so the number does not jitter
def read(knob):
    total = 0
    for i in range(32):
        total += knob.read_u16()
    return total // 32

last = [read(knob) for knob in knobs]
print('Starting values:')
for pin, value in zip(ADC_PINS, last):
    print('  GP', pin, '=', value)
print('Now turn one knob at a time clockwise. Press Ctrl-C to stop.')

while True:
    for i in range(len(knobs)):
        value = read(knobs[i])
        change = value - last[i]
        if abs(change) > MOVED:
            direction = 'UP' if change > 0 else 'DOWN'
            print('GP', ADC_PINS[i], 'went', direction, 'to', value)
            last[i] = value
    sleep(0.1)
