# Lab 02: Hardware Probe
# Filename: 02-probe.py
# Version: 1.0.0
#
# A detailed check of the Pico, both rotary encoder knobs and the 12-pixel
# strip. It prints board info, checks config.py, checks the pin levels,
# lights the first, middle and last pixel of the strip, waits for you to
# press and turn each knob, and ends with TEST PASS or TEST FAIL.
# Run it in Thonny with config.py saved on the Pico.
# Not yet tested on hardware.
#
# Wiring under test:
#   Strip data      -> GPIO0
#   Knob 1 A (CLK)  -> GPIO2
#   Knob 1 B (DT)   -> GPIO3
#   Knob 1 button   -> GPIO4
#   Knob 2 A (CLK)  -> GPIO6
#   Knob 2 B (DT)   -> GPIO7
#   Knob 2 button   -> GPIO8
#
# Ground: the Pico's GND must reach the strip, both encoders and both knob
# buttons. This program cannot detect a missing ground wire, so check it
# by eye if a knob or the strip does not respond.
#
# Pull-ups: the pin level checks turn on the RP2040's internal weak pull-up
# (about 50-80 kOhm), so a pin that reads 0 while nothing is pressed or
# turned is shorted to GND or wired to the wrong place.

import sys
import os
import gc
from machine import Pin
from neopixel import NeoPixel
from utime import sleep, sleep_ms, ticks_ms, ticks_diff
import config

print("Lab 02: Hardware Probe (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
ROTARY_ENCODER_1_PIN_A = config.ROTARY_ENCODER_1_PIN_A
ROTARY_ENCODER_1_PIN_B = config.ROTARY_ENCODER_1_PIN_B
ROTARY_ENCODER_1_BUTTON_PIN = config.ROTARY_ENCODER_1_BUTTON_PIN
ROTARY_ENCODER_2_PIN_A = config.ROTARY_ENCODER_2_PIN_A
ROTARY_ENCODER_2_PIN_B = config.ROTARY_ENCODER_2_PIN_B
ROTARY_ENCODER_2_BUTTON_PIN = config.ROTARY_ENCODER_2_BUTTON_PIN
BRIGHTNESS = config.BRIGHTNESS

MAX_SAFE_BRIGHTNESS = 0.5     # above this a USB port may not keep up
MILLIAMPS_PER_CHANNEL = 20    # one red, green or blue LED at full brightness
PRESS_TIMEOUT_MS = 15000      # how long we wait for you to press and turn both knobs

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
print("NEOPIXEL_PIN:", NEOPIXEL_PIN)
print("NUMBER_PIXELS:", NUMBER_PIXELS)
print("ROTARY_ENCODER_1_PIN_A:", ROTARY_ENCODER_1_PIN_A)
print("ROTARY_ENCODER_1_PIN_B:", ROTARY_ENCODER_1_PIN_B)
print("ROTARY_ENCODER_1_BUTTON_PIN:", ROTARY_ENCODER_1_BUTTON_PIN)
print("ROTARY_ENCODER_2_PIN_A:", ROTARY_ENCODER_2_PIN_A)
print("ROTARY_ENCODER_2_PIN_B:", ROTARY_ENCODER_2_PIN_B)
print("ROTARY_ENCODER_2_BUTTON_PIN:", ROTARY_ENCODER_2_BUTTON_PIN)
print("BRIGHTNESS  :", BRIGHTNESS)
pins = (NEOPIXEL_PIN, ROTARY_ENCODER_1_PIN_A, ROTARY_ENCODER_1_PIN_B, ROTARY_ENCODER_1_BUTTON_PIN,
        ROTARY_ENCODER_2_PIN_A, ROTARY_ENCODER_2_PIN_B, ROTARY_ENCODER_2_BUTTON_PIN)
if len(set(pins)) != len(pins):
    print("WARNING: two parts in config.py are using the same pin.")
    problems.append("config.py uses the same pin twice")
if not 0 < BRIGHTNESS <= MAX_SAFE_BRIGHTNESS:
    print("WARNING: BRIGHTNESS should be more than 0 and no more than {}.".format(MAX_SAFE_BRIGHTNESS))
    problems.append("BRIGHTNESS in config.py is outside the safe range")
# the worst case is every pixel in the strip showing full white
worst_ma = NUMBER_PIXELS * 3 * MILLIAMPS_PER_CHANNEL * BRIGHTNESS
print("Worst-case current: about {:.0f} mA (every pixel white)".format(worst_ma))

print()
print("=" * 50)
print("Pin level check (internal pull-ups enabled)")
print("=" * 50)
data = Pin(NEOPIXEL_PIN, Pin.IN, Pin.PULL_UP)
a1 = Pin(ROTARY_ENCODER_1_PIN_A, Pin.IN, Pin.PULL_UP)
b1 = Pin(ROTARY_ENCODER_1_PIN_B, Pin.IN, Pin.PULL_UP)
button1 = Pin(ROTARY_ENCODER_1_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
a2 = Pin(ROTARY_ENCODER_2_PIN_A, Pin.IN, Pin.PULL_UP)
b2 = Pin(ROTARY_ENCODER_2_PIN_B, Pin.IN, Pin.PULL_UP)
button2 = Pin(ROTARY_ENCODER_2_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
sleep_ms(10)

level = data.value()
print("Strip data (GPIO{}) idle level: {} ({})".format(
    NEOPIXEL_PIN, level,
    "1 = not shorted, as expected" if level == 1 else "0 = the data wire is touching GND"))
if level == 0:
    problems.append("the strip data pin is shorted to GND")

for name, pin, gpio in (
        ("Knob 1 A", a1, ROTARY_ENCODER_1_PIN_A),
        ("Knob 1 B", b1, ROTARY_ENCODER_1_PIN_B),
        ("Knob 1 button", button1, ROTARY_ENCODER_1_BUTTON_PIN),
        ("Knob 2 A", a2, ROTARY_ENCODER_2_PIN_A),
        ("Knob 2 B", b2, ROTARY_ENCODER_2_PIN_B),
        ("Knob 2 button", button2, ROTARY_ENCODER_2_BUTTON_PIN)):
    level = pin.value()
    print("{} (GPIO{}) idle level: {} ({})".format(
        name, gpio, level,
        "1 = as expected" if level == 1 else "0 = shorted to GND, held down, or wired to the wrong place"))
    if level == 0:
        problems.append("{} reads 0 before you touched it".format(name))

print()
print("=" * 50)
print("Pixel check (look at the strip now)")
print("=" * 50)
strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
show_level = int(255 * BRIGHTNESS)
middle = NUMBER_PIXELS // 2
strip.fill((0, 0, 0))
strip[0] = (show_level, 0, 0)                      # first pixel red
strip[middle] = (0, show_level, 0)                 # middle pixel green
strip[NUMBER_PIXELS - 1] = (0, 0, show_level)      # last pixel blue
strip.write()
print("Pixel 0 should be RED, pixel {} GREEN and pixel {} BLUE.".format(middle, NUMBER_PIXELS - 1))
print("If the strip stays dark, check its data wire and its power wires.")
print("If blue is not at the very end, check NUMBER_PIXELS.")

print()
print("=" * 50)
print("Knob button and rotation check")
print("=" * 50)
print("For EACH knob: press it in once, and give it one turn in either")
print("direction. You have {} seconds.".format(PRESS_TIMEOUT_MS // 1000))

strip.fill((0, 0, 0))
strip.write()

waiting_press = {1: button1, 2: button2}
waiting_turn = {1: a1, 2: a2}
turn_partner = {1: b1, 2: b2}
last_a = {1: a1.value(), 2: a2.value()}
press_pixel = {1: 0, 2: NUMBER_PIXELS - 1}
turn_pixel = {1: 1, 2: NUMBER_PIXELS - 2}

start = ticks_ms()
while (waiting_press or waiting_turn) and ticks_diff(ticks_ms(), start) < PRESS_TIMEOUT_MS:
    for number in list(waiting_press):
        if waiting_press[number].value() == 0:
            print("Knob {} button press seen after {:.1f} seconds.".format(
                number, ticks_diff(ticks_ms(), start) / 1000))
            strip[press_pixel[number]] = (show_level, show_level // 3, 0)   # orange
            strip.write()
            del waiting_press[number]
    for number in list(waiting_turn):
        current_a = waiting_turn[number].value()
        if current_a != last_a[number] and current_a == 0:
            direction = "CCW" if turn_partner[number].value() == current_a else "CW"
            print("Knob {} turn seen ({}) after {:.1f} seconds.".format(
                number, direction, ticks_diff(ticks_ms(), start) / 1000))
            strip[turn_pixel[number]] = (show_level, show_level // 3, 0)    # orange
            strip.write()
            del waiting_turn[number]
        last_a[number] = current_a
    sleep_ms(5)

for number in sorted(waiting_press):
    pin = ROTARY_ENCODER_1_BUTTON_PIN if number == 1 else ROTARY_ENCODER_2_BUTTON_PIN
    print("No press seen on knob {}. Check that its button goes from GPIO{} to a GND pin.".format(number, pin))
    problems.append("no press was seen on knob {}".format(number))

for number in sorted(waiting_turn):
    pin = ROTARY_ENCODER_1_PIN_A if number == 1 else ROTARY_ENCODER_2_PIN_A
    print("No turn seen on knob {}. Check its A and B wires (GPIO{} and the pin next to it).".format(number, pin))
    problems.append("no turn was seen on knob {}".format(number))

sleep(1)
strip.fill((0, 0, 0))
strip.write()

print()
if problems:
    print("TEST FAIL - fix these and run the probe again:")
    for problem in problems:
        print("  -", problem)
else:
    print("TEST PASS - config.py, both knobs and the strip look right")
    print("(check with your eyes that three test pixels lit up on the strip)")
