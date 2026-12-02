# Lab 03: Rotary Color
# Filename: 03-rotary-color.py
# Version: 1.0.0
#
# Each knob sets one color channel for the whole strip: Knob 1 sets RED,
# Knob 2 sets GREEN. Turn a knob clockwise (CW) to raise that channel,
# counterclockwise (CCW) to lower it. BLUE stays off in this lab.
#
# This is the key idea for the rest of the kit: a value stored in a
# variable (the channel) changes what the LEDs do, and an input device
# (the knob) changes the variable.

from machine import Pin
from neopixel import NeoPixel
import config

print("Lab 03: Rotary Color (version 1.0.0)")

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
    current_a1 = a1.value()
    if current_a1 != last_a1 and current_a1 == 0:
        if b1.value() != current_a1:
            red = max(red - STEP, 0)              # clockwise
        else:
            red = min(red + STEP, MAX_CHANNEL)    # counterclockwise
        print("red:", red, " green:", green)
        show_color()
    last_a1 = current_a1

    current_a2 = a2.value()
    if current_a2 != last_a2 and current_a2 == 0:
        if b2.value() != current_a2:
            green = max(green - STEP, 0)             # clockwise
        else:
            green = min(green + STEP, MAX_CHANNEL)   # counterclockwise
        print("red:", red, " green:", green)
        show_color()
    last_a2 = current_a2
