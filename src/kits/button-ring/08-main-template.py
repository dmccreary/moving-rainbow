# Lab 08: Main Template
# Filename: 08-main-template.py
# Version: 1.0.0
#
# The toy program, made for two-year-olds. Every press of a big button does
# something right away, holding several buttons always works, and nothing
# flashes quickly. upload-code.sh saves a copy on the Pico as main.py, so it
# starts by itself when the power switch is turned on.
#
# The small mode button moves to the next mode. One to four white pixels
# show the mode number.
#
#   Mode 1: glow     - hold buttons to mix colors, let go and they fade away
#   Mode 2: comets   - each press sends a comet once around the ring
#   Mode 3: fill up  - each press adds pixels; a full ring becomes a rainbow
#   Mode 4: sparkle  - hold a button to fill the ring with sparkles
# Tested on the kit's Pico: all four modes work.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep, ticks_ms, ticks_diff
from urandom import randint
import config

print("Lab 08: Main Template (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_BUTTON_PIN = config.RED_BUTTON_PIN
GREEN_BUTTON_PIN = config.GREEN_BUTTON_PIN
BLUE_BUTTON_PIN = config.BLUE_BUTTON_PIN
MODE_BUTTON_PIN = config.MODE_BUTTON_PIN
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS

IDLE_MS = 60000          # clear the ring after this long with no presses

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
# red, green and blue, in the same order as the parts of a color
color_buttons = (
    Pin(RED_BUTTON_PIN, Pin.IN, Pin.PULL_UP),
    Pin(GREEN_BUTTON_PIN, Pin.IN, Pin.PULL_UP),
    Pin(BLUE_BUTTON_PIN, Pin.IN, Pin.PULL_UP),
)
mode_button = Pin(MODE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

off = (0, 0, 0)
button_colors = ((255, 0, 0), (0, 255, 0), (0, 0, 255))

# return a color scaled by a number from 0.0 (off) to 1.0 (full),
# and also by BRIGHTNESS so the ring is comfortable to look at
def fade(color, amount):
    scale = amount * BRIGHTNESS
    return (int(color[0] * scale), int(color[1] * scale), int(color[2] * scale))

# blend two colors by keeping the brighter of each part, so pixels where
# comets overlap never go above BRIGHTNESS
def mix(color1, color2):
    return (max(color1[0], color2[0]),
            max(color1[1], color2[1]),
            max(color1[2], color2[2]))

# turn a position counted clockwise from the top into a pixel number
def pixel_at(position):
    return (TOP_PIXEL + position) % NUMBER_PIXELS

def wheel(pos):
    # Input a value 0 to 255 to get a color value.
    # The colors are a transition r - g - b - back to r.
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)

# Each mode function draws ONE step and returns, so the main loop can check
# the buttons between steps. "held" and "pressed" are lists of three True or
# False values for red, green and blue. "held" stays True while a button is
# down. "pressed" is True only at the moment it goes down.

# Mode 1: each color glows while its button is held, then fades away
glow = [0.0, 0.0, 0.0]

def draw_glow(held, pressed):
    for c in range(3):
        glow[c] = 1.0 if held[c] else glow[c] * 0.94
    strip.fill(fade((255 * glow[0], 255 * glow[1], 255 * glow[2]), 1))

# Mode 2: each press sends a comet once around the ring
TAIL = 8
MAX_COMETS = 8
comets = []              # each comet is a list: [steps taken, color]

def draw_comets(held, pressed):
    for c in range(3):
        if pressed[c] and len(comets) < MAX_COMETS:
            comets.append([0, button_colors[c]])
    strip.fill(off)
    for comet in comets[:]:
        head = comet[0] // 2             # move one pixel every two steps
        for t in range(TAIL):
            # draw only the part of the comet that is on its one lap
            if 0 <= head - t < NUMBER_PIXELS:
                pixel = pixel_at(head - t)
                strip[pixel] = mix(strip[pixel], fade(comet[1], (1 - t / TAIL) ** 2))
        comet[0] += 1
        if comet[0] // 2 >= NUMBER_PIXELS + TAIL:
            comets.remove(comet)

# Mode 3: each press adds pixels until the ring is full, then a rainbow spins
PIXELS_PER_PRESS = 3
PARTY_STEPS = 200        # how long the rainbow spins
filled = []              # the color of each pixel added so far
party = [0]              # steps left in the rainbow

def draw_fill_up(held, pressed):
    if party[0] > 0:
        for i in range(NUMBER_PIXELS):
            hue = (i * 256 // NUMBER_PIXELS + party[0] * 4) % 256
            strip[pixel_at(i)] = fade(wheel(hue), 1)
        party[0] -= 1
        return
    for c in range(3):
        if pressed[c]:
            for i in range(PIXELS_PER_PRESS):
                if len(filled) < NUMBER_PIXELS:
                    filled.append(button_colors[c])
    strip.fill(off)
    for i in range(len(filled)):
        strip[pixel_at(i)] = fade(filled[i], 1)
    if len(filled) == NUMBER_PIXELS:
        filled.clear()
        party[0] = PARTY_STEPS

# Mode 4: sparkles in the color of each button that is held
def draw_sparkle(held, pressed):
    for i in range(NUMBER_PIXELS):
        r, g, b = strip[i]
        strip[i] = (int(r * 0.9), int(g * 0.9), int(b * 0.9))
    for c in range(3):
        # a press always makes a sparkle, and holding makes more
        if pressed[c] or (held[c] and randint(1, 100) <= 50):
            strip[randint(0, NUMBER_PIXELS - 1)] = fade(button_colors[c], 1)

# To add your own mode, write a draw function and add a line here.
modes = (
    ("glow", draw_glow),
    ("comets", draw_comets),
    ("fill up", draw_fill_up),
    ("sparkle", draw_sparkle),
)

# forget everything the modes were drawing and turn the ring off
def clear_all():
    for c in range(3):
        glow[c] = 0.0
    comets.clear()
    filled.clear()
    party[0] = 0
    strip.fill(off)

# clear the ring, then show the mode number as white pixels at the top
def start_mode(number):
    print("Mode", number + 1, "-", modes[number][0])
    clear_all()
    for i in range(number + 1):
        strip[pixel_at(i)] = fade((255, 255, 255), 1)
    strip.write()
    sleep(0.6)
    strip.fill(off)

mode = 0
last_held = [False, False, False]
last_mode_held = False
last_touch = ticks_ms()
start_mode(mode)

while True:
    # change mode only at the moment the mode button goes down
    mode_held = mode_button.value() == 0
    if mode_held and not last_mode_held:
        mode = (mode + 1) % len(modes)      # % goes back to 0 after the last mode
        start_mode(mode)
        last_touch = ticks_ms()
    last_mode_held = mode_held

    held = [button.value() == 0 for button in color_buttons]
    pressed = [held[c] and not last_held[c] for c in range(3)]
    last_held = held

    if True in held:
        last_touch = ticks_ms()
    elif ticks_diff(ticks_ms(), last_touch) > IDLE_MS:
        # nobody is playing, so stop using the batteries to light the ring
        clear_all()
        last_touch = ticks_ms()

    modes[mode][1](held, pressed)
    strip.write()            # one write per step
    sleep(0.02)              # this short wait also ignores button bounce
