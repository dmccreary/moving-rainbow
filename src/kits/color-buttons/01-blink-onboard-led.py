# Lab 01: Blink the Onboard LED
# Filename: 01-blink-onboard-led.py
# Version: 1.1.0
#
# Checks that your Pico is alive. No wiring needed.
# Not yet tested on hardware.

from machine import Pin
from utime import sleep

VERSION = "1.1.0"
print("01-blink-onboard-led.py version", VERSION)

# the name "LED" works on a Pico, Pico 2, Pico W and Pico 2 W
led = Pin("LED", Pin.OUT)

while True:
    led.toggle()
    sleep(0.5)
