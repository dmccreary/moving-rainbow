# Demo Program: Main Template (not a numbered lab)
# Filename: main-template.py
# Version: 1.0.0
#
# Labs 04, 05, 06 and 07 in one program. Press the mode button on GPIO 15
# to move to the next mode. After the last mode it goes back to mode 1.
#
#   Mode 1: color mixer      Mode 3: color match game
#   Mode 2: color recipe     Mode 4: comet

from machine import ADC, Pin
from neopixel import NeoPixel
from utime import sleep, ticks_ms, ticks_diff
from urandom import choice
import config

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
RED_POT_PIN = config.RED_POT_PIN
GREEN_POT_PIN = config.GREEN_POT_PIN
BLUE_POT_PIN = config.BLUE_POT_PIN
BUTTON_PIN_1 = config.BUTTON_PIN_1
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
red_knob = ADC(RED_POT_PIN)
green_knob = ADC(GREEN_POT_PIN)
blue_knob = ADC(BLUE_POT_PIN)
# PULL_UP makes the pin read 1 until the button connects it to GND
button = Pin(BUTTON_PIN_1, Pin.IN, Pin.PULL_UP)

# read a knob and return a number from 0 to 255
def read_knob(knob):
    # average several readings so the number does not jitter
    total = 0
    for i in range(16):
        total += knob.read_u16()
    raw = total // 16            # 0 to 65535
    # knobs rarely reach the very ends, so trim a little off each side
    level = (raw - 800) * 255 // 63900
    return max(0, min(255, level))

# dim a color by BRIGHTNESS to stay within what USB can power
def dim(color):
    return (int(color[0] * BRIGHTNESS), int(color[1] * BRIGHTNESS), int(color[2] * BRIGHTNESS))

# read all three knobs as one (red, green, blue) color
def read_color():
    return (read_knob(red_knob), read_knob(green_knob), read_knob(blue_knob))

# Each mode function draws ONE step and returns, so the main loop can
# check the button between steps.

# Mode 1: all the pixels show the mixed color
def color_mixer():
    strip.fill(dim(read_color()))

# Mode 2: a bar for each color, then the mix
BAR = NUMBER_PIXELS // 4

def color_recipe():
    color = read_color()
    for c in range(3):
        amount = color[c] * BAR / 255
        for i in range(BAR):
            part = max(0, min(1, amount - i))
            bar_color = [0, 0, 0]
            bar_color[c] = 255 * part
            strip[c * BAR + i] = dim(bar_color)
    for i in range(BAR * 3, NUMBER_PIXELS):
        strip[i] = dim(color)

# Mode 3: match the secret color
HALF = NUMBER_PIXELS // 2
CLOSE_ENOUGH = 40
LEVELS = (0, 128, 255)

def new_target(old):
    while True:
        target = (choice(LEVELS), choice(LEVELS), choice(LEVELS))
        if target != (0, 0, 0) and target != old:
            return target

target = new_target(None)
win_time = None          # when the last match happened

def match_game():
    global target, win_time
    if win_time is not None:
        # flash the winning color for 2 seconds, then pick a new one
        elapsed = ticks_diff(ticks_ms(), win_time)
        if elapsed < 2000:
            strip.fill(dim(target) if (elapsed // 200) % 2 else (0, 0, 0))
        else:
            win_time = None
            target = new_target(target)
        return
    mix = read_color()
    for i in range(NUMBER_PIXELS):
        strip[i] = dim(target if i < HALF else mix)
    if all(abs(mix[c] - target[c]) <= CLOSE_ENOUGH for c in range(3)):
        print('You matched', target, 'with', mix)
        win_time = ticks_ms()

# Mode 4: the knobs set the comet's color, speed and tail length
def wheel(pos):
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)

head = 0
last_move = 0

def comet():
    global head, last_move
    color = wheel(read_knob(red_knob))
    delay_ms = 300 - read_knob(green_knob) * 280 // 255
    tail = 1 + read_knob(blue_knob) * (NUMBER_PIXELS - 2) // 255
    if ticks_diff(ticks_ms(), last_move) >= delay_ms:
        head = (head + 1) % NUMBER_PIXELS
        last_move = ticks_ms()
    strip.fill((0, 0, 0))
    for t in range(tail):
        amount = (1 - t / tail) ** 2
        strip[(head - t) % NUMBER_PIXELS] = dim((color[0] * amount, color[1] * amount, color[2] * amount))

modes = (color_mixer, color_recipe, match_game, comet)
mode = 0                 # position in the list, starting at 0
was_pressed = False

print('Mode 1')
while True:
    pressed = button.value() == 0
    # change mode only at the moment the button goes down
    if pressed and not was_pressed:
        mode = (mode + 1) % len(modes)
        win_time = None
        print('Mode', mode + 1)
    was_pressed = pressed

    modes[mode]()
    strip.write()
    sleep(0.02)          # this short wait also ignores button bounce
