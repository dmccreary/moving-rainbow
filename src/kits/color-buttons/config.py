# Color Buttons Kit Configuration file
# Filename: config.py
# Version: 1.4.0
#
# This file contains the hardware configuration for your kit.
# It is imported by each program.
#
# The kit is a box with a 24-pixel NeoPixel ring, four buttons inside
# the ring (red, green, blue and yellow), a MAX98357A I2S amplifier with a
# speaker, and a power switch.
#
# Power: three AA batteries (about 4.5 volts) go through the power switch
# and a diode to VSYS. The ring's 5V wire also goes to VSYS. The
# amplifier's VIN goes to 3V3(OUT), pin 36: on VSYS the sound was distorted.

VERSION = "1.4.0"         # programs print this when they start

# ------------------------------------------------------------ NeoPixel ring
NEOPIXEL_PIN = 0
NUMBER_PIXELS = 24

# The number of the pixel at the top of the ring (12 o'clock), halfway
# between the red button and the green button. Run 02-test-neopixel.py to
# find the right number for your box.
TOP_PIXEL = 6

# Every color is multiplied by this number. Keep it low: small children
# look straight at the ring.
BRIGHTNESS = 0.15

# ----------------------------------------------------------------- buttons
# One leg of each button goes to its pin and the other leg goes to GND.
# A button reads 1 when it is released and 0 when it is pressed.
#
# Inside the ring, going clockwise from the top left:
RED_BUTTON_PIN = 12       # top left
GREEN_BUTTON_PIN = 13     # top right
BLUE_BUTTON_PIN = 14      # bottom right
YELLOW_BUTTON_PIN = 15    # bottom left

# --------------------------------------------------------------- amplifier
# CROSS TWO WIRES. The amp board prints its pins in the order LRC, BCLK,
# DIN, GAIN, but MicroPython needs LRC on the pin right AFTER BCLK. So
# BCLK goes to GP18 and LRC goes to GP19.
I2S_BCLK_PIN = 18
I2S_LRC_PIN = 19
I2S_DIN_PIN = 20
I2S_GAIN_PIN = 21
I2S_ID = 0

# The amplifier's own loudness: 9 (GAIN pin left floating) or 12 (held low).
GAIN_DB = 9

# Software loudness, 0 (silent) to 100. KEEP IT AT 40 OR LOWER: the
# amplifier runs from 3V3(OUT), which can only supply about 300 mA.
VOLUME = 30

# Sound samples per second. The recordings must use this rate too.
# At 16000 the tones were full of noise; at 48000 they are clear.
SAMPLE_RATE = 48000

# The Pico's clock speed. This one divides evenly into the sound rate.
CPU_HZ = 153600000

# --------------------------------------------------------------------- toy
# Hold RED and GREEN together this long to change to the next mode.
MODE_HOLD_MS = 2000
# After a press, ignore new presses for this long, so a slap on two buttons
# does not cut the sound off at once.
PRESS_GAP_MS = 250
# Lights out after this long with no presses. Any button wakes the toy.
IDLE_SLEEP_MS = 60000
