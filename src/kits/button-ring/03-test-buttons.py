# Lab 03: Test the Buttons
# Filename: 03-test-buttons.py
# Version: 1.0.0
#
# Prints a message when each button is pressed or released, and counts the
# presses. The LED on the Pico board is on while any button is held.
# This program does not use the ring, so it works before the ring is wired.
# Tested on the kit's Pico: all four buttons work.

from machine import Pin
from utime import sleep
import config

print("Lab 03: Test the Buttons (version 1.0.0)")

# hardware settings from config.py
RED_BUTTON_PIN = config.RED_BUTTON_PIN
GREEN_BUTTON_PIN = config.GREEN_BUTTON_PIN
BLUE_BUTTON_PIN = config.BLUE_BUTTON_PIN
MODE_BUTTON_PIN = config.MODE_BUTTON_PIN
BUILT_IN_LED_PIN = 25    # the LED on the Pico board

led = Pin(BUILT_IN_LED_PIN, Pin.OUT)

names = ("Red", "Green", "Blue", "Mode")
pins = (RED_BUTTON_PIN, GREEN_BUTTON_PIN, BLUE_BUTTON_PIN, MODE_BUTTON_PIN)

# the buttons connect the pin to GND, so a press reads 0
buttons = [Pin(pin, Pin.IN, Pin.PULL_UP) for pin in pins]

last = [1, 1, 1, 1]      # the last value read from each button
counts = [0, 0, 0, 0]    # how many times each button was pressed

print("Press each button. Press Ctrl-C to stop.")
while True:
    for i in range(4):
        now = buttons[i].value()
        if now != last[i]:
            if now == 0:
                counts[i] += 1
                print(names[i], "button (GP%d): pressed, count =" % pins[i], counts[i])
            else:
                print(names[i], "button (GP%d): released" % pins[i])
            last[i] = now
    led.value(1 if 0 in last else 0)
    sleep(0.02)          # this short wait also ignores button bounce
