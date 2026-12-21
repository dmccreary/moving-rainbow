# Lab 07: Battery Check
# Filename: 07-battery-check.py
# Version: 1.0.0
#
# Turns the ring into a battery gauge. The ring fills clockwise from the top:
# a full green ring means fresh batteries, yellow means getting low and red
# means change them soon.
#
# With a USB cable plugged in, this measures the USB power and not the
# batteries. To test the batteries, save this program on the Pico as main.py,
# unplug the USB cable, then turn on the power switch.
#
# How it works: the Pico board sends one third of the VSYS voltage to
# GPIO 29, where it can be measured. This is for the Raspberry Pi Pico. The
# Pico W shares that pin with its radio and needs different code.
# Not yet tested on hardware.

from machine import ADC, Pin
from neopixel import NeoPixel
from utime import sleep
import config

print("Lab 07: Battery Check (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS
VSYS_PIN = 29            # built into the Pico board: one third of VSYS
USB_SENSE_PIN = 24       # built into the Pico board: 1 when USB has power

EMPTY_VOLTS = 3.3        # 1.1 volts for each of the three AA batteries
FULL_VOLTS = 4.5         # 1.5 volts for each battery

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
vsys = ADC(Pin(VSYS_PIN))
usb_sense = Pin(USB_SENSE_PIN, Pin.IN)

level = int(255 * BRIGHTNESS)
red = (level, 0, 0)
yellow = (level, level * 2 // 3, 0)
green = (0, level, 0)

# measure VSYS in volts
def read_volts():
    # average many readings so the number does not jitter
    total = 0
    for i in range(50):
        total += vsys.read_u16()
        sleep(0.002)
    return total / 50 * 3 * 3.3 / 65535

while True:
    volts = read_volts()
    # 0.0 is empty and 1.0 is full
    charge = (volts - EMPTY_VOLTS) / (FULL_VOLTS - EMPTY_VOLTS)
    charge = max(0, min(1, charge))

    if usb_sense.value() == 1:
        print("USB power: {:.2f} volts (unplug USB to test the batteries)".format(volts))
    else:
        print("Batteries: {:.2f} volts".format(volts))

    if charge > 0.5:
        color = green
    elif charge > 0.25:
        color = yellow
    else:
        color = red

    # always light at least one pixel, so a dark ring means no power
    count = max(1, round(charge * NUMBER_PIXELS))
    strip.fill((0, 0, 0))
    for position in range(count):
        strip[(TOP_PIXEL + position) % NUMBER_PIXELS] = color
    strip.write()
    sleep(1)
