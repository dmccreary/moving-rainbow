# Moving Rainbow configuration file for the two-knobs-and-button kit
# Filename: config.py
# Version: 1.1.0
#
# This device has a Raspberry Pi Pico with one 12-pixel NeoPixel strip,
# two rotary encoder knobs (each with its own built-in momentary push
# button - press straight down on the knob to click it), and one more
# standalone momentary push button.
#
#   NeoPixel strip (12 pixels)        -> GPIO0
#
#   Knob 1
#     A (CLK)                         -> GPIO2
#     B (DT)                          -> GPIO3
#     built-in push button            -> GPIO4
#
#   Knob 2
#     A (CLK)                         -> GPIO6
#     B (DT)                          -> GPIO7
#     built-in push button            -> GPIO8
#
#   Button (standalone)               -> GPIO15
#
# Ground: the Pico's GND must reach the strip, both encoders, both knob
# buttons and the standalone button. If a knob's turns or clicks (or the
# button's presses) are not seen, check its ground wire first.
#
# The standalone button's other leg goes straight to GND, with no
# resistor of its own, so the code must turn on the Pico's internal
# pull-up resistor on that pin (Pin.PULL_UP). Unpressed it reads 1;
# pressed it reads 0.

NEOPIXEL_PIN = 0
NUMBER_PIXELS = 12

# Knob 1
ROTARY_ENCODER_1_PIN_A = 2
ROTARY_ENCODER_1_PIN_B = 3
ROTARY_ENCODER_1_BUTTON_PIN = 4

# Knob 2
ROTARY_ENCODER_2_PIN_A = 6
ROTARY_ENCODER_2_PIN_B = 7
ROTARY_ENCODER_2_BUTTON_PIN = 8

# Standalone button - needs Pin.PULL_UP (see note above)
BUTTON_PIN = 15

# Every program multiplies its colors by this number to save power and
# to be easy on the eyes. 0.2 means one fifth of full brightness.
BRIGHTNESS = 0.2
