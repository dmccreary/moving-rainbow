# Lab 11: Two Button Modes
# Filename: 11-two-button-main.py
# Version: 1.0.0
#
# The two buttons work together:
#   TOP button    - go to the next mode
#   BOTTOM button - change a setting of the mode you are in
#
# The modes start out very simple and slowly add more:
#   0        one red pixel blinking slowly (this is where it starts)
#   1        a red dot that goes up row 1 and down row 2
#   2 - 6    the same dot in green, blue, purple, yellow and cyan
#   7 - 15   the patterns from Lab 10, shown on both rows
#   16 - 22  a comet with a fading tail that goes up row 1 and down row 2,
#            in red, orange, yellow, green, blue, cyan and purple
#   23       candle flicker
#   24       random colors
#   25       white sparkles
#   26       running lights
#   27       larson scanner
#   28       a rainbow that flows up row 1 and down row 2
# After the last mode it goes back to mode 0.
#
# What the BOTTOM button changes:
#   modes 0 to 6    - speed: slow, medium, fast
#   modes 16 to 22  - speed: five speeds, from slow to fast
#   (a new mode always starts slow)
#   modes 7 to 15 and 24 to 28 - brightness: five levels, from 1 out of 256
#                   for a dark room up to BRIGHTNESS in config.py. The level
#                   stays the same when you go to the next of these modes.
#   mode 23 (candle) - brightness: seven levels, with extra dim ones
#
# To make it start when the power goes on, save this program on the Pico
# with the name main.py (config.py must be on the Pico too).
# Tested on the kit.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms, ticks_ms, ticks_diff
from random import randint, random
from math import sin, pi
import config

print("Lab 11: Two Button Modes (version 1.0.0)")

# hardware settings from config.py
NEOPIXEL_STRIP_1_PIN = config.NEOPIXEL_STRIP_1_PIN
NEOPIXEL_STRIP_2_PIN = config.NEOPIXEL_STRIP_2_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
BUTTON_1_PIN = config.BUTTON_1_PIN
BUTTON_2_PIN = config.BUTTON_2_PIN
BRIGHTNESS = config.BRIGHTNESS

MODE_BUTTON_PIN = BUTTON_2_PIN       # the top button - swap these two
SETTING_BUTTON_PIN = BUTTON_1_PIN    # if yours are the other way around

DEBOUNCE_MS = 30                     # ignore the button's bouncing

# the speeds the bottom button steps through: milliseconds between steps
BLINK_TIMES = (1000, 500, 250)       # the blinking pixel: on, then the same off
DOT_TIMES = (200, 120, 60)           # the dot
COMET_TIMES = (200, 140, 90, 60, 40) # the comet

# the brightness levels the bottom button steps through: the brightest
# part of a color, out of 255. The last level matches BRIGHTNESS in config.py.
LEVELS = (1, 3, 8, 20, int(255 * BRIGHTNESS))
CANDLE_LEVELS = (1, 2, 3, 5, 10, 25, int(255 * BRIGHTNESS))
START_LEVEL = 0                      # 0 is the first level (1 out of 256)
CANDLE_START_LEVEL = 0

# the total number of pixels in the loop: up row 1, then down row 2
LOOP_PIXELS = NUMBER_PIXELS * 2

strip1 = NeoPixel(Pin(NEOPIXEL_STRIP_1_PIN), NUMBER_PIXELS)
strip2 = NeoPixel(Pin(NEOPIXEL_STRIP_2_PIN), NUMBER_PIXELS)

# the buttons connect the pin to GND, so a press reads 0
mode_button = Pin(MODE_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
setting_button = Pin(SETTING_BUTTON_PIN, Pin.IN, Pin.PULL_UP)

brightness = BRIGHTNESS    # the brightness modes change this

# return a color scaled by a number from 0.0 (off) to 1.0 (full),
# and also by the brightness
def fade(color, amount):
    scale = amount * brightness
    # round to the nearest whole number, so dim colors don't all become 0
    r = int(color[0] * scale + 0.5)
    g = int(color[1] * scale + 0.5)
    b = int(color[2] * scale + 0.5)
    # at the very dimmest level, keep a lit pixel from going dark
    if r + g + b == 0 and amount > 0 and max(color) > 0:
        if color[0] >= color[1] and color[0] >= color[2]:
            r = 1
        elif color[1] >= color[2]:
            g = 1
        else:
            b = 1
    return (r, g, b)

red = (255, 0, 0)
orange = (255, 60, 0)
yellow = (255, 150, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
purple = (180, 0, 255)
cyan = (0, 255, 255)
pink = (255, 40, 120)
white = (255, 255, 255)
flame = (255, 90, 15)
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

# set one pixel of the loop: positions 0 to 12 go up row 1,
# and positions 13 to 25 come back down row 2
def set_loop_pixel(position, color):
    position = position % LOOP_PIXELS
    if position < NUMBER_PIXELS:
        strip1[position] = color
    else:
        strip2[LOOP_PIXELS - 1 - position] = color

def clear_both():
    strip1.fill(off)
    strip2.fill(off)

# ----- mode 0: one blinking pixel ---------------------------------------

def blink_first_pixel(step):
    clear_both()
    if step % 2 == 0:
        strip1[0] = fade(red, 1)

# ----- modes 1 to 6: a dot that goes around the loop --------------------

# make a drawing function for a dot of one color
def dot(color):
    def draw(step):
        clear_both()
        set_loop_pixel(step, fade(color, 1))
    return draw

# ----- modes 7 to 15: the patterns from Lab 10 --------------------------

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

# make a drawing function that shows one pattern on both rows
def both_rows(pattern):
    def draw(step):
        pattern(strip1, step)
        pattern(strip2, step)
    return draw

# ----- modes 16 to 22: a comet that goes around the loop ----------------

TAIL = (1.0, 0.5, 0.25, 0.12, 0.06)         # the head, then the fading tail

def comet(color):
    def draw(step):
        clear_both()
        for i in range(len(TAIL)):
            set_loop_pixel(step - i, fade(color, TAIL[i]))
    return draw

# ----- mode 23: candle flicker ------------------------------------------

# every pixel remembers its own flame size so it can change smoothly
flames = [[1.0] * NUMBER_PIXELS, [1.0] * NUMBER_PIXELS]

def candle(step):
    for row, strip in ((0, strip1), (1, strip2)):
        for i in range(NUMBER_PIXELS):
            target = 0.5 + 0.5 * random()             # a new flame size
            flames[row][i] = flames[row][i] * 0.6 + target * 0.4
            strip[i] = fade(flame, flames[row][i])

# ----- mode 24: random colors -------------------------------------------

# start with every pixel a random color
colors = [[wheel(randint(0, 255)) for i in range(NUMBER_PIXELS)] for row in range(2)]

def random_colors(step):
    for row, strip in ((0, strip1), (1, strip2)):
        # change one pixel in each row to a new random color
        colors[row][randint(0, NUMBER_PIXELS - 1)] = wheel(randint(0, 255))
        for i in range(NUMBER_PIXELS):
            strip[i] = fade(colors[row][i], 1)

# ----- mode 25: white sparkles ------------------------------------------

sparkles = [[0.0] * NUMBER_PIXELS, [0.0] * NUMBER_PIXELS]

def white_sparkles(step):
    for row, strip in ((0, strip1), (1, strip2)):
        glow = sparkles[row]
        for i in range(NUMBER_PIXELS):
            glow[i] = glow[i] * 0.75                  # every sparkle fades
            if glow[i] < 0.08:
                glow[i] = 0
        # start a new sparkle sometimes, and always if the row went dark
        if random() < 0.4 or max(glow) == 0:
            glow[randint(0, NUMBER_PIXELS - 1)] = 1.0
        for i in range(NUMBER_PIXELS):
            strip[i] = fade(white, glow[i]) if glow[i] > 0 else off

# ----- mode 26: running lights ------------------------------------------

WAVE_LENGTH = 8                              # pixels from one bright spot to the next

def running_lights(step):
    color = wheel(step * 2)                  # the color slowly changes
    for i in range(NUMBER_PIXELS):
        wave = (sin((i - step) * 2 * pi / WAVE_LENGTH) + 1) / 2
        strip1[i] = fade(color, 0.05 + 0.95 * wave)
        strip2[i] = fade(color, 0.05 + 0.95 * wave)

# ----- mode 27: larson scanner ------------------------------------------

GLOW = (1.0, 0.3, 0.08)                      # the eye, then its glow on each side

def larson_scanner(step):
    last = NUMBER_PIXELS - 1
    eye = step % (last * 2)
    if eye > last:
        eye = last * 2 - eye                 # on the way back
    clear_both()
    for i in range(NUMBER_PIXELS):
        distance = abs(i - eye)
        if distance < len(GLOW):
            strip1[i] = fade(red, GLOW[distance])
            strip2[i] = fade(red, GLOW[distance])

# ----- mode 28: a rainbow that flows around the loop --------------------

def rainbow_loop(step):
    for position in range(LOOP_PIXELS):
        set_loop_pixel(position, fade(wheel(position * 256 // LOOP_PIXELS - step * 6), 1))

# ----- the list of modes ------------------------------------------------

# each mode is (drawing function, speeds, brightness levels)
# - with no brightness levels (None), the bottom button changes the speed
# - with brightness levels, the bottom button changes the brightness, and
#   the mode always runs at its one speed
MODES = (
    (blink_first_pixel, BLINK_TIMES, None),         # 0
    (dot(red), DOT_TIMES, None),                    # 1
    (dot(green), DOT_TIMES, None),
    (dot(blue), DOT_TIMES, None),
    (dot(purple), DOT_TIMES, None),
    (dot(yellow), DOT_TIMES, None),
    (dot(cyan), DOT_TIMES, None),
    (both_rows(all_red), (100,), LEVELS),           # 7
    (both_rows(all_yellow), (100,), LEVELS),
    (both_rows(all_green), (100,), LEVELS),
    (both_rows(all_blue), (100,), LEVELS),
    (both_rows(rainbow), (100,), LEVELS),
    (both_rows(moving_rainbow), (100,), LEVELS),
    (both_rows(bouncing_light), (100,), LEVELS),
    (both_rows(fill_up), (100,), LEVELS),
    (both_rows(breathing), (100,), LEVELS),
    (comet(red), COMET_TIMES, None),                # 16
    (comet(orange), COMET_TIMES, None),
    (comet(yellow), COMET_TIMES, None),
    (comet(green), COMET_TIMES, None),
    (comet(blue), COMET_TIMES, None),
    (comet(cyan), COMET_TIMES, None),
    (comet(purple), COMET_TIMES, None),
    (candle, (100,), CANDLE_LEVELS),                # 23
    (random_colors, (200,), LEVELS),                # 24
    (white_sparkles, (60,), LEVELS),                # 25
    (running_lights, (80,), LEVELS),                # 26
    (larson_scanner, (80,), LEVELS),                # 27
    (rainbow_loop, (60,), LEVELS),                  # 28
)

# remembers a button so that one press counts only once
class Button:
    def __init__(self, pin):
        self.pin = pin
        self.was_pressed = False
        self.changed_at = ticks_ms()

    # true only at the moment the button goes down
    def new_press(self):
        pressed = self.pin.value() == 0
        now = ticks_ms()
        if pressed == self.was_pressed or ticks_diff(now, self.changed_at) < DEBOUNCE_MS:
            return False
        self.was_pressed = pressed
        self.changed_at = now
        return pressed

top = Button(mode_button)
bottom = Button(setting_button)

mode = 0
speed = 0                   # which of the mode's speeds we are using
# which brightness level each list of levels is on - it stays the same
# when you change modes
level = {LEVELS: START_LEVEL, CANDLE_LEVELS: CANDLE_START_LEVEL}
step = 0
changed = True              # draw the first picture right away
last_step_at = ticks_ms()

while True:
    draw, times, levels = MODES[mode]

    if top.new_press():
        mode = (mode + 1) % len(MODES)
        draw, times, levels = MODES[mode]
        speed = 0           # a new mode starts slow
        step = 0
        changed = True
        print("Mode", mode)

    if bottom.new_press():
        if levels is None:
            speed = (speed + 1) % len(times)
            print("Mode", mode, "speed", speed + 1)
        else:
            level[levels] = (level[levels] + 1) % len(levels)
            print("Mode", mode, "brightness level", level[levels] + 1)
        if mode == 0:
            step = 0        # light the pixel now so the press can be seen
        changed = True

    if levels is None:
        brightness = BRIGHTNESS
        wait = times[speed]
    else:
        brightness = levels[level[levels]] / 255
        wait = times[0]

    if changed:
        last_step_at = ticks_ms()
    elif ticks_diff(ticks_ms(), last_step_at) >= wait:
        last_step_at = ticks_ms()
        step += 1
        changed = True

    # write each row at most once each time around the loop
    if changed:
        draw(step)
        strip1.write()
        strip2.write()
        changed = False

    sleep_ms(5)
