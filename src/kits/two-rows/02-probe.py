# Lab 02: Hardware Probe
# Filename: 02-probe.py
# Version: 1.0.0
#
# A detailed check of the Pico, the two buttons and the two rows of pixels.
# It prints board info, checks config.py, checks the pin levels, lights the
# first, middle and last pixel of each row, waits for you to press both
# buttons and ends with TEST PASS or TEST FAIL.
# Run it in Thonny with config.py saved on the Pico.
# Not yet tested on hardware.
#
# Wiring under test:
#   Row 1 data -> GPIO0
#   Row 2 data -> GPIO1
#   Button 1   -> GPIO15 to GND
#   Button 2   -> GPIO14 to GND
#
# Ground: the breadboard has two separate ground rails. The top rail is for
# the rows of pixels and the bottom rail is for the buttons. BOTH rails must
# be connected to the Pico's GND. If only the bottom rail is connected, the
# buttons still work and print their messages, but the pixels do not respond.
# This program cannot detect a missing ground wire, so check it by eye.
#
# Pull-ups: the pin level checks turn on the RP2040's internal weak pull-up
# (about 50-80 kOhm), so a pin that reads 0 while nothing is pressed is
# shorted to GND or wired to the wrong place.

import sys
import os
import gc
from machine import Pin
from neopixel import NeoPixel
from utime import sleep, sleep_ms, ticks_ms, ticks_diff
import config

print("Lab 02: Hardware Probe (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_STRIP_1_PIN = config.NEOPIXEL_STRIP_1_PIN
NEOPIXEL_STRIP_2_PIN = config.NEOPIXEL_STRIP_2_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BUTTON_1_PIN = config.BUTTON_1_PIN
BUTTON_2_PIN = config.BUTTON_2_PIN
BRIGHTNESS = config.BRIGHTNESS

MAX_SAFE_BRIGHTNESS = 0.5     # above this a USB port may not keep up
MILLIAMPS_PER_CHANNEL = 20    # one red, green or blue LED at full brightness
PRESS_TIMEOUT_MS = 10000      # how long we wait for you to press the buttons

problems = []

print("=" * 50)
print("Board / system info")
print("=" * 50)
u = os.uname()
print("release :", u.release)
print("machine :", u.machine)
print("platform:", sys.platform)
gc.collect()
free = gc.mem_free()
alloc = gc.mem_alloc()
print("RAM free : {} bytes ({:.1f} KB)".format(free, free / 1024))
print("RAM total: {} bytes ({:.1f} KB)".format(free + alloc, (free + alloc) / 1024))
try:
    fs = os.statvfs("/")
    print("Flash free: {:.1f} KB of {:.1f} KB".format(fs[0] * fs[3] / 1024, fs[0] * fs[2] / 1024))
except OSError as e:
    print("Flash info unavailable:", e)

print()
print("=" * 50)
print("config.py check")
print("=" * 50)
print("NEOPIXEL_STRIP_1_PIN:", NEOPIXEL_STRIP_1_PIN)
print("NEOPIXEL_STRIP_2_PIN:", NEOPIXEL_STRIP_2_PIN)
print("NUMBER_PIXELS (each row):", NUMBER_PIXELS)
print("BUTTON_1_PIN:", BUTTON_1_PIN)
print("BUTTON_2_PIN:", BUTTON_2_PIN)
print("BRIGHTNESS  :", BRIGHTNESS)
pins = (NEOPIXEL_STRIP_1_PIN, NEOPIXEL_STRIP_2_PIN, BUTTON_1_PIN, BUTTON_2_PIN)
if len(set(pins)) != len(pins):
    print("WARNING: two parts in config.py are using the same pin.")
    problems.append("config.py uses the same pin twice")
if not 0 < BRIGHTNESS <= MAX_SAFE_BRIGHTNESS:
    print("WARNING: BRIGHTNESS should be more than 0 and no more than {}.".format(MAX_SAFE_BRIGHTNESS))
    problems.append("BRIGHTNESS in config.py is outside the safe range")
# the worst case is every pixel in both rows showing full white
worst_ma = 2 * NUMBER_PIXELS * 3 * MILLIAMPS_PER_CHANNEL * BRIGHTNESS
print("Worst-case current: about {:.0f} mA (every pixel white)".format(worst_ma))

print()
print("=" * 50)
print("Pin level check (internal pull-ups enabled)")
print("=" * 50)
button1 = Pin(BUTTON_1_PIN, Pin.IN, Pin.PULL_UP)
button2 = Pin(BUTTON_2_PIN, Pin.IN, Pin.PULL_UP)
data1 = Pin(NEOPIXEL_STRIP_1_PIN, Pin.IN, Pin.PULL_UP)
data2 = Pin(NEOPIXEL_STRIP_2_PIN, Pin.IN, Pin.PULL_UP)
sleep_ms(10)

for number, button, pin in ((1, button1, BUTTON_1_PIN), (2, button2, BUTTON_2_PIN)):
    level = button.value()
    print("Button {} (GPIO{}) idle level: {} ({})".format(
        number, pin, level,
        "1 = not pressed, as expected" if level == 1 else "0 = held down, or the wire is shorted to GND"))
    if level == 0:
        problems.append("button {} reads pressed before you touched it".format(number))

for number, data, pin in ((1, data1, NEOPIXEL_STRIP_1_PIN), (2, data2, NEOPIXEL_STRIP_2_PIN)):
    level = data.value()
    print("Row {} data (GPIO{}) idle level: {} ({})".format(
        number, pin, level,
        "1 = not shorted, as expected" if level == 1 else "0 = the data wire is touching GND"))
    if level == 0:
        problems.append("the row {} data pin is shorted to GND".format(number))

print()
print("=" * 50)
print("Pixel check (look at both rows now)")
print("=" * 50)
strip1 = NeoPixel(Pin(NEOPIXEL_STRIP_1_PIN), NUMBER_PIXELS)
strip2 = NeoPixel(Pin(NEOPIXEL_STRIP_2_PIN), NUMBER_PIXELS)
level = int(255 * BRIGHTNESS)
middle = NUMBER_PIXELS // 2
for strip in (strip1, strip2):
    strip.fill((0, 0, 0))
    strip[0] = (level, 0, 0)                      # first pixel red
    strip[middle] = (0, level, 0)                 # middle pixel green
    strip[NUMBER_PIXELS - 1] = (0, 0, level)      # last pixel blue
    strip.write()
print("In EACH row, pixel 0 should be RED, pixel {} GREEN and pixel {} BLUE.".format(middle, NUMBER_PIXELS - 1))
print("If a row stays dark, check its data wire and its power wires.")
print("If the rows do not respond, check that the TOP ground rail (pixels)")
print("is connected to the Pico's GND, not just the bottom rail (buttons).")
print("If blue is not at the very end of a row, check NUMBER_PIXELS.")

print()
print("=" * 50)
print("Button press check")
print("=" * 50)
print("Press each button once (you have {} seconds)...".format(PRESS_TIMEOUT_MS // 1000))
waiting = {1: button1, 2: button2}
strips = {1: strip1, 2: strip2}
start = ticks_ms()
while waiting and ticks_diff(ticks_ms(), start) < PRESS_TIMEOUT_MS:
    for number in list(waiting):
        if waiting[number].value() == 0:
            print("Button {} press seen after {:.1f} seconds.".format(number, ticks_diff(ticks_ms(), start) / 1000))
            # fill that button's row orange to say thank you
            strips[number].fill((level, level // 3, 0))
            strips[number].write()
            del waiting[number]
    sleep_ms(10)

for number in sorted(waiting):
    pin = BUTTON_1_PIN if number == 1 else BUTTON_2_PIN
    print("No press seen on button {}. Check that it goes from GPIO{} to a GND pin.".format(number, pin))
    problems.append("no press was seen on button {}".format(number))

sleep(1)
for strip in (strip1, strip2):
    strip.fill((0, 0, 0))
    strip.write()

print()
if problems:
    print("TEST FAIL - fix these and run the probe again:")
    for problem in problems:
        print("  -", problem)
else:
    print("TEST PASS - config.py, the buttons and the data pins look right")
    print("(check with your eyes that three test pixels lit up in each row)")
