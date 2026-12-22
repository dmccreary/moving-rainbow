# Moving Rainbow Configuration file
# Filename: config.py
# Version: 1.2.0
#
# This file contains the hardware configuration for the Tilt-a-Rainbow
# kit. It is imported by each program.

# 16x16 NeoPixel matrix (256 pixels)
NEOPIXEL_PIN = 0
MATRIX_WIDTH = 16
MATRIX_HEIGHT = 16
NUMBER_PIXELS = MATRIX_WIDTH * MATRIX_HEIGHT
# Two settings describe how the pixels are numbered. Hold the kit in your
# hands and run 06-walk-pixels.py to see the path.
#
# SERPENTINE: True if the path is a zig-zag, where every other line of pixels
# runs backwards. False if every line runs in the same direction.
SERPENTINE = True
# FIRST_LINE: the corner where pixel 0 is, then the corner where the first line
# of 16 pixels ends. U is upper, L is lower, then L is left, R is right.
# "LR-UR" starts in the lower right and moves to the upper right.
# "UL-UR" starts in the upper left and moves to the upper right.
# Run 07-xy-corners.py to check: red must be in the upper left corner.
FIRST_LINE = "LR-UR"

# The xy() functions use these three values. They are worked out from
# FIRST_LINE, so do not change them.
START_LOWER = FIRST_LINE[0] == "L"
START_RIGHT = FIRST_LINE[1] == "R"
LINES_ARE_COLUMNS = FIRST_LINE[1] == FIRST_LINE[4]

# Largest color number that is safe when ALL 256 pixels are lit at once.
# 256 pixels at (8, 8, 8) draw about 480 mA, close to what a USB port supplies.
# Programs that light only a few pixels can use bigger numbers.
LEVEL = 8

# Two mode buttons, each wired from its GPIO pin to GND
BUTTON_PIN_1 = 14
BUTTON_PIN_2 = 15

# Accelerometer on I2C bus 0 (GP16 is SDA, GP17 is SCL)
# LIS3DH accelerometer. 0x19 is the usual address (0x18 if SDO is tied to GND).
# Run 02-probe.py to check.
ACCEL_I2C_ID = 0
ACCEL_SDA_PIN = 16
ACCEL_SCL_PIN = 17
ACCEL_ADDRESS = 0x19

# How the accelerometer is mounted. Run 10-accel-bubble.py to check: the dot
# must slide toward the low side.
# FLIP_X: change this if the dot goes the wrong way when you tilt left or right.
# FLIP_Y: change this if it goes the wrong way when you tilt forward or back.
# SWAP_XY: change this if a left or right tilt moves the dot up or down.
FLIP_X = True
FLIP_Y = False
SWAP_XY = False
