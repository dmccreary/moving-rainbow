# Lab 06: Color Buttons
# Filename: 06-color-buttons.py
# Version: 1.1.0
#
# A toy for a two-year-old on the Simon kit hardware. Every press does
# something nice right away, and there is no wrong answer.
#
# upload-code.sh saves a copy on the Pico as main.py, so the toy starts
# by itself when the power switch is turned on.
#
# FOR GROWN-UPS: hold RED and GREEN together for 2 seconds to change modes.
# The toy remembers the mode when it is switched off.
#   1  Colors    the ring takes the button's color, with its note and name
#   2  Music     each press plays the next note of "Twinkle, Twinkle"
#   3  Rainbow   each press adds a light; a full ring makes a party
#   4  Firefly   a light flies in circles; any press catches it
#
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms, ticks_ms, ticks_diff, ticks_add
import os
import config
from speaker import Speaker, WAV_BLOCK
from array import array

VERSION = "1.1.0"
print("06-color-buttons.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS
MODE_HOLD_MS = config.MODE_HOLD_MS
PRESS_GAP_MS = config.PRESS_GAP_MS
IDLE_SLEEP_MS = config.IDLE_SLEEP_MS
BUTTON_PINS = (config.RED_BUTTON_PIN, config.GREEN_BUTTON_PIN,
               config.BLUE_BUTTON_PIN, config.YELLOW_BUTTON_PIN)

# the buttons are numbered clockwise from the top left
RED, GREEN, BLUE, YELLOW = 0, 1, 2, 3
BUTTON_NUMBERS = (RED, GREEN, BLUE, YELLOW)
NAMES = ("red", "green", "blue", "yellow")
COLORS = ((255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 170, 0))
# the middle of each button's quarter, counted clockwise from the top
MIDDLE = (21, 3, 9, 15)
COLOR_NOTES = (659, 784, 523, 1047)      # the same notes as Simon

# the modes
COLOR_MODE, MUSIC_MODE, RAINBOW_MODE, FIREFLY_MODE = 0, 1, 2, 3
MODE_NAMES = ("colors", "music", "rainbow", "firefly")
MODE_FILE = "mode.txt"

# "Twinkle, Twinkle, Little Star"
C, D, E, F, G, A = 523, 587, 659, 698, 784, 880
SONG = (C, C, G, G, A, A, G,  F, F, E, E, D, D, C,
        G, G, F, F, E, E, D,  G, G, F, F, E, E, D,
        C, C, G, G, A, A, G,  F, F, E, E, D, D, C)

# a climbing scale for the rainbow mode
CLIMB = (523, 587, 659, 784, 880, 1047, 1175, 1319)

SOFT = 0.12               # how bright the waiting lights are
HELD_LIGHT_MS = 5000      # a button held longer than this stops lighting
DEBOUNCE_MS = 25
FRAME_MS = 30             # how often the ring is redrawn
FLY_MS = 110              # the firefly takes this long to move one pixel
PARTY_MS = 3000

OFF = (0, 0, 0)

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
buttons = [Pin(pin, Pin.IN, Pin.PULL_UP) for pin in BUTTON_PINS]
speaker = Speaker()

# every note is worked out once, so it can start the moment a button is hit
NOTES = {}
for freq in COLOR_NOTES + SONG + CLIMB:
    if freq not in NOTES:
        NOTES[freq] = speaker.note(freq)


# ------------------------------------------------------------------ sounds
# A sound is handed out in small pieces, so the program can keep watching
# the buttons while it plays. A new sound simply replaces the old one.

playing = None


def note_pieces(freq, ms):
    note = NOTES[freq]
    yield note.attack
    for _ in range(max(0, ms // note.ms - 2)):
        yield note.loop
    yield note.release


def voice_pieces(name):
    """The recording sounds/NAME.wav, or nothing if there is none."""
    path = "sounds/{}.wav".format(name)
    try:
        os.stat(path)
    except OSError:
        return
    try:
        with open(path, "rb") as f:
            size = speaker._find_data(f)
            block = memoryview(array("h", bytes(WAV_BLOCK)))
            while size > 1:
                count = min(size, WAV_BLOCK) // 2
                chunk = block[:count]
                if f.readinto(chunk) != count * 2:
                    break
                for i in range(count):
                    chunk[i] = chunk[i] * speaker.volume // 100
                yield chunk
                size -= count * 2
    except (OSError, ValueError) as error:
        print("Cannot play {}: {}".format(path, error))


def tune(notes, ms, voice=None):
    """Some notes in a row, then a recording if one is named."""
    for freq in notes:
        yield from note_pieces(freq, ms)
    if voice:
        yield from voice_pieces(voice)


def play(sound):
    global playing
    if playing:
        playing.close()
    playing = sound
    pump()


def pump():
    """Keep about 40 ms of sound waiting in the speaker."""
    global playing
    while playing and speaker.queued_ms() < 40:
        try:
            speaker.write(next(playing))
        except StopIteration:
            playing = None


# ------------------------------------------------------------------ lights

def color_of(color, amount=1.0):
    """A color scaled by amount and by BRIGHTNESS."""
    scale = amount * BRIGHTNESS
    return (int(color[0] * scale), int(color[1] * scale),
            int(color[2] * scale))


def wheel(pos):
    """A rainbow color for any number (it repeats every 256)."""
    pos = pos % 256
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)


def set_position(position, color):
    """Color one pixel, counted clockwise from the top."""
    strip[(TOP_PIXEL + position) % NUMBER_PIXELS] = color


def draw_quarters(amount):
    """Each quarter in the color of the button next to it."""
    for button in BUTTON_NUMBERS:
        for step in range(-3, 3):
            set_position(MIDDLE[button] + step,
                         color_of(COLORS[button], amount))


def draw_bloom(button, age):
    """The color spreads from its button until it fills the ring."""
    reach = 1 + age // 20
    for position in range(NUMBER_PIXELS):
        away = abs((position - MIDDLE[button] + 12) % NUMBER_PIXELS - 12)
        set_position(position,
                     color_of(COLORS[button]) if away <= reach else OFF)


# ----------------------------------------------------------------- buttons

down = [False, False, False, False]
changed_at = [ticks_ms()] * 4


def poll():
    """Read the buttons. Returns a list of the ones just pressed."""
    pressed = []
    now = ticks_ms()
    for button in BUTTON_NUMBERS:
        is_down = buttons[button].value() == 0
        if (is_down != down[button]
                and ticks_diff(now, changed_at[button]) > DEBOUNCE_MS):
            down[button] = is_down
            changed_at[button] = now
            if is_down:
                pressed.append(button)
    return pressed


# -------------------------------------------------------------------- toy

mode = COLOR_MODE
last_button = None        # the last press that did something
pressed_at = ticks_ms()
song_step = 0
lights = [OFF] * NUMBER_PIXELS     # for the music and rainbow modes
filled = 0
party_until = None


def load_mode():
    try:
        with open(MODE_FILE) as f:
            return int(f.read()) % len(MODE_NAMES)
    except (OSError, ValueError):
        return COLOR_MODE


def save_mode():
    try:
        with open(MODE_FILE, "w") as f:
            f.write(str(mode))
    except OSError as error:
        print("Cannot save the mode:", error)


def start_over():
    """Forget the song and the lights."""
    global last_button, song_step, filled, party_until
    last_button = None
    party_until = None
    song_step = 0
    filled = 0
    for position in range(NUMBER_PIXELS):
        lights[position] = OFF


def start_party(now):
    global party_until
    party_until = ticks_add(now, PARTY_MS)
    play(tune((523, 659, 784, 1047, 784, 1047), 180, "yay"))


def press(button, now):
    """Do something nice."""
    global last_button, pressed_at, song_step, filled
    last_button = button
    pressed_at = now

    if mode == COLOR_MODE:
        play(tune((COLOR_NOTES[button],), 400, NAMES[button]))

    elif mode == MUSIC_MODE:
        if song_step % NUMBER_PIXELS == 0:
            for position in range(NUMBER_PIXELS):
                lights[position] = OFF
        lights[song_step % NUMBER_PIXELS] = COLORS[button]
        play(tune((SONG[song_step],), 450))
        song_step += 1
        if song_step == len(SONG):
            song_step = 0
            start_party(now)

    elif mode == RAINBOW_MODE:
        lights[filled] = wheel(filled * 256 // NUMBER_PIXELS)
        play(tune((CLIMB[filled % len(CLIMB)],), 250))
        filled += 1
        if filled == NUMBER_PIXELS:
            start_party(now)

    else:                                   # firefly: a happy giggle
        play(tune((784, 1047, 784, 1319), 90))


def draw(now):
    age = ticks_diff(now, pressed_at)
    if party_until is not None:
        for position in range(NUMBER_PIXELS):
            set_position(position, color_of(
                wheel(position * 256 // NUMBER_PIXELS - now // 4)))

    elif mode == COLOR_MODE:
        held = (last_button is not None and down[last_button]
                and age < HELD_LIGHT_MS)
        if last_button is not None and (held or playing or age < 700):
            draw_bloom(last_button, age)
        else:
            draw_quarters(SOFT)

    elif mode == FIREFLY_MODE:
        if last_button is not None and age < 900:
            # caught: the firefly blinks in the button's color
            if (age // 150) % 2 == 0:
                for position in range(NUMBER_PIXELS):
                    set_position(position, color_of(COLORS[last_button]))
            else:
                strip.fill(OFF)
        else:
            strip.fill(OFF)
            head = (now // FLY_MS) % NUMBER_PIXELS
            for tail in range(4):
                set_position(head - tail,
                             color_of((200, 255, 40), 1.0 / (1 + tail * 2)))

    else:                                   # music and rainbow
        strip.fill(OFF)
        for position in range(NUMBER_PIXELS):
            set_position(position, color_of(lights[position]))
        if lights[0] == OFF:                # nothing yet: a soft hint
            draw_quarters(SOFT)
    strip.write()


def announce():
    """Say which mode this is: 1 to 4 beeps and lit quarters."""
    strip.fill(OFF)
    for quarter in range(mode + 1):
        for step in range(6):
            set_position(quarter * 6 + step, color_of((255, 255, 255)))
        strip.write()
        play(tune((1047,), 120))
        while playing:
            pump()
            sleep_ms(2)
        sleep_ms(200)
    play(tune((), 0, MODE_NAMES[mode]))
    while playing:
        pump()
        sleep_ms(2)
    sleep_ms(500)


def wait_for_release():
    poll()
    while any(down):
        sleep_ms(5)
        poll()


def next_mode():
    global mode, pressed_at
    mode = (mode + 1) % len(MODE_NAMES)
    print("Mode", mode + 1, MODE_NAMES[mode])
    save_mode()
    start_over()
    play(tune((), 0))       # stop whatever was playing
    announce()
    wait_for_release()
    pressed_at = ticks_ms()


def hello():
    """The power-on show: a rainbow spins once while the colors sing."""
    play(tune(COLOR_NOTES, 150, "hello"))
    step = 0
    while step < NUMBER_PIXELS or playing:
        for position in range(NUMBER_PIXELS):
            set_position(position, color_of(wheel(
                (position - step) * 256 // NUMBER_PIXELS))
                if position <= step else OFF)
        strip.write()
        pump()
        sleep_ms(30)
        step += 1


def main():
    global mode, pressed_at, party_until
    mode = load_mode()
    print("Mode", mode + 1, MODE_NAMES[mode])
    hello()
    wait_for_release()
    pressed_at = ticks_ms()
    asleep = False
    drawn_at = ticks_ms()
    combo_since = None

    while True:
        new = poll()
        now = ticks_ms()

        if new:
            asleep = False
            # during a party, or right after a press, extra hits are ignored
            if party_until is None and (
                    last_button is None
                    or ticks_diff(now, pressed_at) >= PRESS_GAP_MS):
                press(new[0], now)

        # red and green together, and only those two, changes the mode
        if (down[RED] and down[GREEN]
                and not down[BLUE] and not down[YELLOW]):
            if combo_since is None:
                combo_since = now
            elif ticks_diff(now, combo_since) >= MODE_HOLD_MS:
                combo_since = None
                asleep = False
                next_mode()
                continue
        else:
            combo_since = None

        if party_until is not None and ticks_diff(now, party_until) >= 0:
            start_over()
            pressed_at = now

        pump()

        if not asleep and ticks_diff(now, pressed_at) > IDLE_SLEEP_MS:
            asleep = True
            play(tune((), 0))
            strip.fill(OFF)
            strip.write()
        elif not asleep and ticks_diff(now, drawn_at) >= FRAME_MS:
            drawn_at = now
            draw(now)
        sleep_ms(20 if asleep else 2)


main()
