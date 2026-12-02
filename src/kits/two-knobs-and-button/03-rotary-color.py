# Lab 03: Rotary Color
# Filename: 03-rotary-color.py
# Version: 1.1.0
#
# Each knob sets one color channel for the whole strip: Knob 1 sets RED,
# Knob 2 sets GREEN. Turn a knob clockwise (CW) to raise that channel,
# counterclockwise (CCW) to lower it. BLUE stays off in this lab.
#
# This is the key idea for the rest of the kit: a value stored in a
# variable (the channel) changes what the LEDs do, and an input device
# (the knob) changes the variable.
#
# A cheap mechanical knob does not switch cleanly: as it turns, its
# contacts chatter open and closed for a couple of milliseconds before
# settling. Reading A the instant it changes can catch that chatter and
# report a click that did not really happen, or get the direction wrong,
# especially on a slow turn. read_knob() waits a couple of milliseconds
# after A first changes and checks that it is still changed before it
# believes the click - this is standard software debouncing.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms
import config

print("Lab 03: Rotary Color (version 1.1.0)")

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

STEP = 8             # how much one knob click raises or lowers a channel
MAX_CHANNEL = 255     # a NeoPixel color channel runs from 0 to 255
DEBOUNCE_MS = 5       # settle time for the encoder contacts - raise this
                      # if clicks still skip around, lower it if turning
                      # feels sluggish


# Check one knob for a click. last_a is the pin_a value we saw last time we
# checked (the caller keeps track of it between calls). Returns the new
# last_a and how much to change the channel by: -STEP, +STEP, or 0 for no
# click.
def read_knob(pin_a, pin_b, last_a):
    current_a = pin_a.value()
    if current_a != last_a and current_a == 0:
        sleep_ms(DEBOUNCE_MS)              # let the contacts stop chattering
        if pin_a.value() == 0:             # still turned: a real click
            if pin_b.value() != 0:
                return current_a, -STEP    # clockwise: lower the channel
            else:
                return current_a, STEP     # counterclockwise: raise the channel
    return current_a, 0


# The two channels the knobs control. Blue stays off in this lab.
red = 0
green = 0


# Fill the whole strip with the current color (scaled by BRIGHTNESS)
def show_color():
    color = (int(red * BRIGHTNESS), int(green * BRIGHTNESS), 0)
    for i in range(NUMBER_PIXELS):
        strip[i] = color
    strip.write()


print("Turn Knob 1 for RED, Knob 2 for GREEN.")
show_color()

while True:
    last_a1, delta1 = read_knob(a1, b1, last_a1)
    last_a2, delta2 = read_knob(a2, b2, last_a2)

    if delta1 or delta2:
        red = min(max(red + delta1, 0), MAX_CHANNEL)
        green = min(max(green + delta2, 0), MAX_CHANNEL)
        print("red:", red, " green:", green)
        show_color()
