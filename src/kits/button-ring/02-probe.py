# Lab 02: Hardware Probe
# Filename: 02-probe.py
# Version: 1.0.0
#
# A detailed check of the Pico, the four buttons and the ring. It prints
# board info, checks config.py, checks the pin levels, lights four test
# pixels, then asks you to press each button by name. If two button wires
# are swapped, it tells you what to change in config.py. It ends with
# TEST PASS or TEST FAIL.
# Run it in Thonny with config.py saved on the Pico.
# Tested on the kit's Pico, except for the button press check.
#
# Wiring under test:
#   Ring data    -> GPIO0
#   Red button   -> GPIO12 to GND
#   Green button -> GPIO13 to GND
#   Blue button  -> GPIO14 to GND
#   Mode button  -> GPIO15 to GND
#
# Power: the ring's 5V wire goes to VSYS, not VBUS. VBUS only has power when
# a USB cable is plugged in, so a ring on VBUS would pass this test and then
# stay dark on batteries. This program cannot detect that, so check by eye.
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
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_BUTTON_PIN = config.RED_BUTTON_PIN
GREEN_BUTTON_PIN = config.GREEN_BUTTON_PIN
BLUE_BUTTON_PIN = config.BLUE_BUTTON_PIN
MODE_BUTTON_PIN = config.MODE_BUTTON_PIN
BRIGHTNESS = config.BRIGHTNESS

MAX_SAFE_BRIGHTNESS = 0.5     # above this a USB port may not keep up
MILLIAMPS_PER_CHANNEL = 20    # one red, green or blue LED at full brightness
PRESS_TIMEOUT_MS = 30000      # how long we wait for each button

problems = []

print("=" * 50)
print("Board / system info")
print("=" * 50)
u = os.uname()
print("release :", u.release)
print("machine :", u.machine)
print("platform:", sys.platform)
gc.collect()
print("RAM free: {:.1f} KB".format(gc.mem_free() / 1024))

print()
print("=" * 50)
print("config.py check")
print("=" * 50)
print("NEOPIXEL_PIN    :", NEOPIXEL_PIN)
print("NUMBER_PIXELS   :", NUMBER_PIXELS)
print("RED_BUTTON_PIN  :", RED_BUTTON_PIN)
print("GREEN_BUTTON_PIN:", GREEN_BUTTON_PIN)
print("BLUE_BUTTON_PIN :", BLUE_BUTTON_PIN)
print("MODE_BUTTON_PIN :", MODE_BUTTON_PIN)
print("BRIGHTNESS      :", BRIGHTNESS)
pins = (NEOPIXEL_PIN, RED_BUTTON_PIN, GREEN_BUTTON_PIN, BLUE_BUTTON_PIN, MODE_BUTTON_PIN)
if len(set(pins)) != len(pins):
    print("WARNING: two parts in config.py are using the same pin.")
    problems.append("config.py uses the same pin twice")
if not 0 < BRIGHTNESS <= MAX_SAFE_BRIGHTNESS:
    print("WARNING: BRIGHTNESS should be more than 0 and no more than {}.".format(MAX_SAFE_BRIGHTNESS))
    problems.append("BRIGHTNESS in config.py is outside the safe range")
# the worst case is every pixel showing full white
worst_ma = NUMBER_PIXELS * 3 * MILLIAMPS_PER_CHANNEL * BRIGHTNESS
print("Worst-case current: about {:.0f} mA (every pixel white)".format(worst_ma))

print()
print("=" * 50)
print("Pin level check (internal pull-ups enabled)")
print("=" * 50)
level = int(255 * BRIGHTNESS)
# each entry: name, setting in config.py, pin number, color for the ring
button_info = (
    ("RED", "RED_BUTTON_PIN", RED_BUTTON_PIN, (level, 0, 0)),
    ("GREEN", "GREEN_BUTTON_PIN", GREEN_BUTTON_PIN, (0, level, 0)),
    ("BLUE", "BLUE_BUTTON_PIN", BLUE_BUTTON_PIN, (0, 0, level)),
    ("MODE", "MODE_BUTTON_PIN", MODE_BUTTON_PIN, (level // 2, level // 2, level // 2)),
)
buttons = {}                  # pin number -> Pin object
for name, setting, pin, color in button_info:
    buttons[pin] = Pin(pin, Pin.IN, Pin.PULL_UP)
data = Pin(NEOPIXEL_PIN, Pin.IN, Pin.PULL_UP)
sleep_ms(10)

stuck = []                    # pins that read pressed before anyone touched them
for name, setting, pin, color in button_info:
    if buttons[pin].value() == 1:
        print("{} button (GPIO{}) reads 1: not pressed, as expected".format(name, pin))
    else:
        print("{} button (GPIO{}) reads 0: held down, or the wire is shorted to GND".format(name, pin))
        problems.append("the {} button reads pressed before you touched it".format(name))
        stuck.append(pin)

if data.value() == 1:
    print("Ring data (GPIO{}) reads 1: not shorted, as expected".format(NEOPIXEL_PIN))
else:
    print("Ring data (GPIO{}) reads 0: the data wire is touching GND".format(NEOPIXEL_PIN))
    problems.append("the ring data pin is shorted to GND")

print()
print("=" * 50)
print("Pixel check (look at the ring now)")
print("=" * 50)
strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
strip.fill((0, 0, 0))
strip[0] = (level, 0, 0)                                              # red
strip[1] = (0, level, 0)                                              # green
strip[2] = (0, 0, level)                                              # blue
strip[NUMBER_PIXELS - 1] = (level // 2, level // 2, level // 2)       # white
strip.write()
print("You should see four lit pixels in a row: WHITE, RED, GREEN, BLUE.")
print("They are the last pixel, then pixels 0, 1 and 2.")
print("If the ring is dark, check its data wire, its GND and its 5V wire to VSYS.")
print("If the white pixel is not beside the red one, check NUMBER_PIXELS.")

# return a list of the button pins that are pressed now, skipping stuck ones
def pressed_pins():
    return [pin for pin in buttons if pin not in stuck and buttons[pin].value() == 0]

# wait for a press and return the pins that went to 0 (an empty list means none)
def wait_for_press():
    start = ticks_ms()
    while ticks_diff(ticks_ms(), start) < PRESS_TIMEOUT_MS:
        if pressed_pins():
            sleep_ms(30)          # let the contacts stop bouncing
            found = pressed_pins()
            if found:
                return found
        sleep_ms(10)
    return []

# wait until every button is released, but not forever
def wait_for_release():
    start = ticks_ms()
    while pressed_pins() and ticks_diff(ticks_ms(), start) < PRESS_TIMEOUT_MS:
        sleep_ms(10)
    sleep_ms(50)

print()
print("=" * 50)
print("Button press check")
print("=" * 50)
found_pins = {}               # setting in config.py -> the pin that was seen
for name, setting, pin, color in button_info:
    if pin in stuck:
        print("Skipping the {} button because it is stuck at 0.".format(name))
        continue
    print("Press the {} button (you have {} seconds)...".format(name, PRESS_TIMEOUT_MS // 1000))
    found = wait_for_press()
    if not found:
        print("  No press seen. Check that it goes from GPIO{} to a GND pin.".format(pin))
        problems.append("no press was seen on the {} button".format(name))
    elif len(found) > 1:
        print("  More than one pin went to 0:", sorted(found))
        problems.append("the {} button changed more than one pin".format(name))
    else:
        found_pins[setting] = found[0]
        if found[0] == pin:
            print("  OK: seen on GPIO{}.".format(pin))
            # fill the ring with the button's color to say thank you
            strip.fill(color)
            strip.write()
        else:
            print("  Seen on GPIO{}, but config.py says GPIO{}.".format(found[0], pin))
            problems.append("the {} button is on GPIO{}, not GPIO{}".format(name, found[0], pin))
    wait_for_release()

# if every button works but some are swapped, show the lines to change
seen = list(found_pins.values())
if len(set(seen)) == len(button_info):
    changes = [info for info in button_info if found_pins[info[1]] != info[2]]
    if changes:
        print()
        print("Move the wires, or change these lines in config.py:")
        for name, setting, pin, color in changes:
            print("  {} = {}".format(setting, found_pins[setting]))

sleep(1)
strip.fill((0, 0, 0))
strip.write()

print()
if problems:
    print("TEST FAIL - fix these and run the probe again:")
    for problem in problems:
        print("  -", problem)
else:
    print("TEST PASS - config.py, the buttons and the data pin look right")
    print("(check with your eyes that the four test pixels were correct)")
