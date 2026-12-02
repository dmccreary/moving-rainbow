# Lab 04: Color Wheel and Moving Pixel
# Filename: 04-wheel-move.py
# Version: 1.1.0
#
# Knob 1 picks a color from the color wheel (red -> orange -> yellow ->
# green -> blue -> purple -> back to red), going all the way around the
# wheel in one full turn of the knob. Knob 2 moves a single lit pixel of
# that color along the strip; every other pixel stays off.
#
# Uses the same debounce-protected read_knob() idea as Lab 03, since a
# cheap mechanical knob needs a moment to settle before you trust a click.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms
import config

print("Lab 04: Color Wheel and Moving Pixel (version 1.1.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
ROTARY_ENCODER_1_PIN_A = config.ROTARY_ENCODER_1_PIN_A
ROTARY_ENCODER_1_PIN_B = config.ROTARY_ENCODER_1_PIN_B
ROTARY_ENCODER_2_PIN_A = config.ROTARY_ENCODER_2_PIN_A
ROTARY_ENCODER_2_PIN_B = config.ROTARY_ENCODER_2_PIN_B
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

# Encoder pins (buttons are not used in this lab)
a1 = Pin(ROTARY_ENCODER_1_PIN_A, Pin.IN, Pin.PULL_UP)
b1 = Pin(ROTARY_ENCODER_1_PIN_B, Pin.IN, Pin.PULL_UP)
a2 = Pin(ROTARY_ENCODER_2_PIN_A, Pin.IN, Pin.PULL_UP)
b2 = Pin(ROTARY_ENCODER_2_PIN_B, Pin.IN, Pin.PULL_UP)
last_a1 = a1.value()
last_a2 = a2.value()

DEBOUNCE_MS = 5       # settle time for the encoder contacts - see Lab 03


# Check one knob for a click. last_a is the pin_a value we saw last time we
# checked (the caller keeps track of it between calls). Returns the new
# last_a and a direction: -1 for clockwise, +1 for counterclockwise, or 0
# for no click.
def read_knob(pin_a, pin_b, last_a):
    current_a = pin_a.value()
    if current_a != last_a and current_a == 0:
        sleep_ms(DEBOUNCE_MS)              # let the contacts stop chattering
        if pin_a.value() == 0:             # still turned: a real click
            if pin_b.value() != 0:
                return current_a, -1       # clockwise
            else:
                return current_a, 1        # counterclockwise
    return current_a, 0


# The color wheel: position 0-255 in, an (r, g, b) color out
def color_wheel(pos):
    pos = pos % 256
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    elif pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    else:
        pos -= 170
        return (pos * 3, 0, 255 - pos * 3)


# This knob has 20 click positions (detents) per full turn, so dividing the
# wheel into 20 steps makes one full turn go all the way around it once.
CLICKS_PER_TURN = 20

knob1_click = 0   # Knob 1: which of the 20 click positions it is at
hue = 0           # the color wheel position (0-255) that click maps to
position = 0      # Knob 2: which pixel is lit (0 to NUMBER_PIXELS - 1)


# Clear the strip and light only "position" with the current wheel color
def show():
    red, green, blue = color_wheel(hue)
    strip.fill((0, 0, 0))
    strip[position] = (int(red * BRIGHTNESS), int(green * BRIGHTNESS), int(blue * BRIGHTNESS))
    strip.write()


print("Turn Knob 1 to change the color. Turn Knob 2 to move the pixel.")
show()

while True:
    last_a1, delta1 = read_knob(a1, b1, last_a1)
    last_a2, delta2 = read_knob(a2, b2, last_a2)

    if delta1:
        knob1_click = (knob1_click + delta1) % CLICKS_PER_TURN
        hue = (knob1_click * 256) // CLICKS_PER_TURN
    if delta2:
        position = (position + delta2) % NUMBER_PIXELS

    if delta1 or delta2:
        print("hue:", hue, " position:", position)
        show()
