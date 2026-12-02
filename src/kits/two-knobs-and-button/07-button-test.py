# Lab 07: Button Test
# Filename: 07-button-test.py
# Version: 1.0.0
#
# This program tests all three momentary push buttons: Knob 1's built-in
# button, Knob 2's built-in button, and the standalone button. Press any
# one and a message prints to the console with its name and a running
# count.
#
#   Knob 1 button   -> GPIO4  (config.ROTARY_ENCODER_1_BUTTON_PIN)
#   Knob 2 button   -> GPIO8  (config.ROTARY_ENCODER_2_BUTTON_PIN)
#   Button          -> GPIO15 (config.BUTTON_PIN)
#
# All three connect their pin to GND when pressed, so each uses the
# internal PULL_UP resistor: the pin reads 1 (up) when not pressed and 0
# (down) when pressed.
#
# A 200ms debounce (tracked separately for each button) keeps one press
# from registering as several presses.

import utime
from machine import Pin
import config

print("Lab 07: Button Test (version 1.0.0)")

# hardware settings from config.py
ROTARY_ENCODER_1_BUTTON_PIN = config.ROTARY_ENCODER_1_BUTTON_PIN
ROTARY_ENCODER_2_BUTTON_PIN = config.ROTARY_ENCODER_2_BUTTON_PIN
BUTTON_PIN = config.BUTTON_PIN

knob1_button = Pin(ROTARY_ENCODER_1_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
knob2_button = Pin(ROTARY_ENCODER_2_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# Toggle the built-in LED for visual feedback on each press
builtin_led = Pin(25, Pin.OUT)

DEBOUNCE_MS = 200

# How many times each button has been pressed, and when we last counted a
# press on it (used for debounce)
knob1_button_count = 0
knob1_button_last_time = 0
knob2_button_count = 0
knob2_button_last_time = 0
button_count = 0
button_last_time = 0


# The interrupt callback - get in and out quickly
def button_callback(pin):
    global knob1_button_count, knob1_button_last_time
    global knob2_button_count, knob2_button_last_time
    global button_count, button_last_time

    now = utime.ticks_ms()
    if pin is knob1_button:
        if utime.ticks_diff(now, knob1_button_last_time) > DEBOUNCE_MS:
            knob1_button_count += 1
            knob1_button_last_time = now
            print("Knob 1 button pressed (GPIO", ROTARY_ENCODER_1_BUTTON_PIN,
                  ") - count:", knob1_button_count)
            builtin_led.toggle()
    elif pin is knob2_button:
        if utime.ticks_diff(now, knob2_button_last_time) > DEBOUNCE_MS:
            knob2_button_count += 1
            knob2_button_last_time = now
            print("Knob 2 button pressed (GPIO", ROTARY_ENCODER_2_BUTTON_PIN,
                  ") - count:", knob2_button_count)
            builtin_led.toggle()
    else:
        if utime.ticks_diff(now, button_last_time) > DEBOUNCE_MS:
            button_count += 1
            button_last_time = now
            print("Button pressed (GPIO", BUTTON_PIN, ") - count:", button_count)
            builtin_led.toggle()


# Register the handler for the falling edge (button press) of each button
knob1_button.irq(trigger=Pin.IRQ_FALLING, handler=button_callback)
knob2_button.irq(trigger=Pin.IRQ_FALLING, handler=button_callback)
button.irq(trigger=Pin.IRQ_FALLING, handler=button_callback)

print("Press Knob 1's button, Knob 2's button, or the standalone button.")

# The interrupt handlers do all the work, so the main loop just waits
while True:
    utime.sleep(1)
