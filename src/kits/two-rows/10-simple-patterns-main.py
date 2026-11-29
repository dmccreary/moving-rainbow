# Lab 10: Simple Patterns
# Filename: 10-simple-patterns-main.py
# Version: 1.0.0
#
# A first light toy for very young children. Each button changes the row
# next to it: press it again to see the next pattern. The two rows work
# on their own, so two children can play at the same time.
#
# Designed for little hands:
#   - every press changes the lights right away
#   - holding a button down counts as one press
#   - no pattern is ever completely dark, and nothing flashes
#   - after the last pattern it goes back to the first one
#
# To make it start when the power goes on, save this program on the Pico
# with the name main.py (config.py must be on the Pico too).
# Tested on the kit running from three AAA batteries.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms, ticks_ms, ticks_diff
import config

print("Lab 10: Simple Patterns (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_STRIP_1_PIN = config.NEOPIXEL_STRIP_1_PIN
NEOPIXEL_STRIP_2_PIN = config.NEOPIXEL_STRIP_2_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BUTTON_1_PIN = config.BUTTON_1_PIN
BUTTON_2_PIN = config.BUTTON_2_PIN
BRIGHTNESS = config.BRIGHTNESS

FRAME_MS = 100           # time between animation steps - bigger is slower
DEBOUNCE_MS = 30         # ignore the button's bouncing for this long

strip1 = NeoPixel(Pin(NEOPIXEL_STRIP_1_PIN), NUMBER_PIXELS)
strip2 = NeoPixel(Pin(NEOPIXEL_STRIP_2_PIN), NUMBER_PIXELS)

# the buttons connect the pin to GND, so a press reads 0
button1 = Pin(BUTTON_1_PIN, Pin.IN, Pin.PULL_UP)
button2 = Pin(BUTTON_2_PIN, Pin.IN, Pin.PULL_UP)

# return a color scaled by a number from 0.0 (off) to 1.0 (full),
# and also by BRIGHTNESS so the lights are comfortable to look at
def fade(color, amount):
    scale = amount * BRIGHTNESS
    return (int(color[0] * scale), int(color[1] * scale), int(color[2] * scale))

red = (255, 0, 0)
yellow = (255, 150, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
purple = (180, 0, 255)
pink = (255, 40, 120)
off = (0, 0, 0)
bright_colors = (red, yellow, green, blue, purple)

# turn a number from 0 to 255 into a color of the rainbow
def wheel(position):
    position = position % 256
    if position < 85:
        return (255 - position * 3, position * 3, 0)
    if position < 170:
        position -= 85
        return (0, 255 - position * 3, position * 3)
    position -= 170
    return (position * 3, 0, 255 - position * 3)

# Each pattern draws one step of its animation. The step number starts at 0
# when the button is pressed and goes up by one every FRAME_MS.

def all_red(strip, step):
    strip.fill(fade(red, 1))

def all_yellow(strip, step):
    strip.fill(fade(yellow, 1))

def all_green(strip, step):
    strip.fill(fade(green, 1))

def all_blue(strip, step):
    strip.fill(fade(blue, 1))

def rainbow(strip, step):
    for i in range(NUMBER_PIXELS):
        strip[i] = fade(wheel(i * 256 // NUMBER_PIXELS), 1)

def moving_rainbow(strip, step):
    for i in range(NUMBER_PIXELS):
        strip[i] = fade(wheel(i * 256 // NUMBER_PIXELS + step * 8), 1)

# a fat light, three pixels wide, that goes back and forth
def bouncing_light(strip, step):
    width = 3
    last_start = NUMBER_PIXELS - width
    start = step % (last_start * 2)
    if start > last_start:
        start = last_start * 2 - start      # on the way back
    color = fade(bright_colors[(step // last_start) % len(bright_colors)], 1)
    strip.fill(off)
    for i in range(start, start + width):
        strip[i] = color

# light one more pixel each step, then start over with a new color
def fill_up(strip, step):
    pause = 5                               # steps to admire the full row
    round_length = NUMBER_PIXELS + pause
    lit = min(step % round_length + 1, NUMBER_PIXELS)
    color = fade(bright_colors[(step // round_length) % len(bright_colors)], 1)
    strip.fill(off)
    for i in range(lit):
        strip[i] = color

# the whole row slowly gets brighter and dimmer
def breathing(strip, step):
    half = 20                               # steps to get from dim to bright
    position = step % (half * 2)
    if position > half:
        position = half * 2 - position
    strip.fill(fade(pink, 0.2 + 0.8 * position / half))

# the order the button steps through - add, remove or move them!
PATTERNS = (
    all_red,
    all_yellow,
    all_green,
    all_blue,
    rainbow,
    moving_rainbow,
    bouncing_light,
    fill_up,
    breathing,
)

# everything we need to remember about one row and its button
class Row:
    def __init__(self, strip, button, first_pattern):
        self.strip = strip
        self.button = button
        self.pattern = first_pattern
        self.step = 0
        self.was_pressed = False
        self.changed_at = ticks_ms()

    def draw(self):
        PATTERNS[self.pattern](self.strip, self.step)
        self.strip.write()

    # true only at the moment the button goes down
    def new_press(self):
        pressed = self.button.value() == 0
        now = ticks_ms()
        if pressed == self.was_pressed or ticks_diff(now, self.changed_at) < DEBOUNCE_MS:
            return False
        self.was_pressed = pressed
        self.changed_at = now
        return pressed

    def next_pattern(self):
        self.pattern = (self.pattern + 1) % len(PATTERNS)
        self.step = 0

# start the two rows on different colors: red and blue
rows = (Row(strip1, button1, 0), Row(strip2, button2, 3))
for row in rows:
    row.draw()

last_frame = ticks_ms()
while True:
    # is it time to move the animations along?
    new_frame = ticks_diff(ticks_ms(), last_frame) >= FRAME_MS
    if new_frame:
        last_frame = ticks_ms()

    # check the buttons very often so that a quick tap is not missed
    for number, row in enumerate(rows, 1):
        pressed = row.new_press()
        if pressed:
            row.next_pattern()
            print("Button", number, "-> pattern", row.pattern + 1)
        elif new_frame:
            row.step += 1
        # draw each row at most once each time around the loop
        if pressed or new_frame:
            row.draw()

    sleep_ms(5)
