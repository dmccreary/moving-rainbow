# Color Buttons Kit Configuration file
# Filename: config.py
# Version: 1.0.0
#
# This file contains the hardware configuration for your kit.
# It is imported by each program.
#
# The kit is a box with a 24-pixel NeoPixel ring, four buttons inside
# the ring (red, green, blue and yellow), a MAX98357A I2S amplifier with a
# speaker, and a power switch.
#
# Power: three AA batteries (about 4.5 volts) go through the power switch
# and a diode to VSYS. The ring's 5V wire and the amplifier's VIN also go
# to VSYS, because the Pico's VBUS pin has no power without a USB cable.

# ------------------------------------------------------------ NeoPixel ring
NEOPIXEL_PIN = 0
NUMBER_PIXELS = 24

# The number of the pixel at the top of the ring (12 o'clock), halfway
# between the red button and the green button. Run 02-test-neopixel.py to
# find the right number for your box.
TOP_PIXEL = 0

# Every color is multiplied by this number. Keep it low: small children
# look straight at the ring.
BRIGHTNESS = 0.15

# ----------------------------------------------------------------- buttons
# One leg of each button goes to its pin and the other leg goes to GND.
# A button reads 1 when it is released and 0 when it is pressed.
#
# Inside the ring, going clockwise from the top left:
RED_BUTTON_PIN = 14       # top left
GREEN_BUTTON_PIN = 15     # top right
BLUE_BUTTON_PIN = 16      # bottom right
YELLOW_BUTTON_PIN = 17    # bottom left

# --------------------------------------------------------------- amplifier
# The same wiring as the Animal Sounds kit in Open Study Buddy.
#
# CROSS TWO WIRES. The amp board prints its pins in the order LRC, BCLK,
# DIN, GAIN, but MicroPython needs LRC on the pin right AFTER BCLK. So
# BCLK goes to GP10 and LRC goes to GP11.
I2S_BCLK_PIN = 10
I2S_LRC_PIN = 11
I2S_DIN_PIN = 12
I2S_GAIN_PIN = 13
I2S_ID = 0

# The amplifier's own loudness: 9 (GAIN pin left floating) or 12 (held low).
GAIN_DB = 9

# Software loudness, 0 (silent) to 100.
VOLUME = 30

# Sound samples per second. The recordings must use this rate too.
SAMPLE_RATE = 16000

# --------------------------------------------------------------------- toy
# Hold RED and GREEN together this long to change to the next mode.
MODE_HOLD_MS = 2000
# After a press, ignore new presses for this long, so a slap on two buttons
# does not cut the sound off at once.
PRESS_GAP_MS = 250
# Lights out after this long with no presses. Any button wakes the toy.
IDLE_SLEEP_MS = 60000
