# Moving Rainbow configuration file for the two-rows kit
# Filename: config.py
# Version: 1.0.0
#
# This device has a Raspberry Pi Pico with two rows of NeoPixels each row containing 13 pixels
# The data lines for the NeoPixels are connected to GPIO pins 0 and 1
# The buttons are connected to GPIO pins 14 and 15
# When the user presses a button, the row next to the button will cycle through
# different modes of the Moving Rainbow effect.
#
# Ground: the top ground rail (pixels) and the bottom ground rail (buttons)
# are separate. Connect BOTH of them to the Pico's GND.

# Row 1 is the row next to button 1, and row 2 is next to button 2.
## Top row
NEOPIXEL_STRIP_1_PIN = 1
NEOPIXEL_STRIP_2_PIN = 0
NUMBER_PIXELS = 13       # pixels in EACH row

# Buttons
BUTTON_1_PIN = 15
BUTTON_2_PIN = 14

# Every program multiplies its colors by this number to save power and
# to be easy on the eyes. 0.2 means one fifth of full brightness.
BRIGHTNESS = 0.2
