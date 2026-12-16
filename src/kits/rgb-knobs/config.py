# RGB Knobs Kit Configuration file
# Filename: config.py
# Version: 1.0.0
#
# This file contains the hardware configuration for your kit.
# It is imported by each program.
#
# The kit has 12 NeoPixels on GPIO 0 and three potentiometers (knobs),
# one each for red, green and blue, plus a mode button.
NEOPIXEL_PIN = 0
NUMBER_PIXELS = 12

# the middle leg of each knob goes to one of the Pico's three ADC pins
RED_POT_PIN = 26      # GP26 (ADC0), the bottom knob
GREEN_POT_PIN = 27    # GP27 (ADC1), the middle knob
BLUE_POT_PIN = 28     # GP28 (ADC2), the top knob

# one leg of the mode button goes to this pin and the other leg to GND
BUTTON_PIN_1 = 15     # GP15

# 12 pixels at full white can pull about 0.7 amps, which is too much for a
# USB port. The programs multiply their colors by this number.
BRIGHTNESS = 0.4
