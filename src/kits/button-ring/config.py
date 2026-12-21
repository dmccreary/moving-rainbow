# Button Ring Kit Configuration file
# Filename: config.py
# Version: 1.0.0
#
# This file contains the hardware configuration for your kit.
# It is imported by each program.
#
# The kit has a 24-pixel NeoPixel ring with three big push buttons in the
# center: one red, one green and one blue. A smaller red mode button is in
# a corner, outside the ring.
#
# Power: three AA batteries (about 4.5 volts) go through the power switch to
# VSYS. The ring's 5V wire must also go to VSYS, because the Pico's VBUS pin
# has no power unless a USB cable is plugged in.
# Turn the power switch OFF before you plug in a USB cable.

NEOPIXEL_PIN = 0
NUMBER_PIXELS = 24

# One leg of each button goes to its pin and the other leg goes to GND.
# The programs turn on the Pico's pull-up resistors (Pin.PULL_UP), so a
# button reads 1 when it is released and 0 when it is pressed.
RED_BUTTON_PIN = 12
GREEN_BUTTON_PIN = 13
BLUE_BUTTON_PIN = 14
MODE_BUTTON_PIN = 15     # the small button in the corner

# The number of the pixel at the top of the ring. Run Lab 05 to find the
# right number for your kit, then change it here.
TOP_PIXEL = 0

# Every program multiplies its colors by this number to save the batteries
# and to be easy on young eyes. 0.2 means one fifth of full brightness.
BRIGHTNESS = 0.2
