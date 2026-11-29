# Lab 03: Test the Buttons
# Filename: 03-test-buttons.py
# Version: 1.0.0
#
# Prints a message when each button is pressed or released, and lights
# a row while its button is held: button 1 lights row 1 red and button 2
# lights row 2 blue.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 03: Test the Buttons (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_STRIP_1_PIN = config.NEOPIXEL_STRIP_1_PIN
NEOPIXEL_STRIP_2_PIN = config.NEOPIXEL_STRIP_2_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BUTTON_1_PIN = config.BUTTON_1_PIN
BUTTON_2_PIN = config.BUTTON_2_PIN
BRIGHTNESS = config.BRIGHTNESS

strip1 = NeoPixel(Pin(NEOPIXEL_STRIP_1_PIN), NUMBER_PIXELS)
strip2 = NeoPixel(Pin(NEOPIXEL_STRIP_2_PIN), NUMBER_PIXELS)

# the buttons connect the pin to GND, so a press reads 0
button1 = Pin(BUTTON_1_PIN, Pin.IN, Pin.PULL_UP)
button2 = Pin(BUTTON_2_PIN, Pin.IN, Pin.PULL_UP)

level = int(255 * BRIGHTNESS)
red = (level, 0, 0)
blue = (0, 0, level)
off = (0, 0, 0)

last1 = 1
last2 = 1
print("Press each button. Press Ctrl-C to stop.")
while True:
    now1 = button1.value()
    now2 = button2.value()
    if now1 != last1:
        print("Button 1 (GP%d):" % BUTTON_1_PIN, "pressed" if now1 == 0 else "released")
        last1 = now1
    if now2 != last2:
        print("Button 2 (GP%d):" % BUTTON_2_PIN, "pressed" if now2 == 0 else "released")
        last2 = now2
    strip1.fill(red if now1 == 0 else off)
    strip2.fill(blue if now2 == 0 else off)
    strip1.write()
    strip2.write()
    sleep(0.02)
