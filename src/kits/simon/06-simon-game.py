# Lab 06: The Simon Game
# Filename: 06-simon-game.py
# Version: 1.1.0
#
# Watch the colors, listen to the notes, then press the buttons in the
# same order. The pattern gets one step longer each round. Match 7
# patterns to win.
#
# upload-code.sh saves a copy on the Pico as main.py, so the game starts
# by itself when the power switch is turned on.
#
# HOLD TWO BUTTONS (at power on, or while the game is waiting):
#   red + yellow (left side)       match  3 patterns
#   red + green (top)              match  5 patterns
#   green + blue (right side)      match 10 patterns
#   blue + yellow (bottom)         match 15 patterns
#   red + blue (diagonal)          change the loudness
#   green + yellow                 free play; to leave, hold two buttons
#                                  for a second
#
# Not yet tested on hardware.

from machine import Pin
from neopixel import NeoPixel
from utime import sleep_ms, ticks_ms, ticks_diff
from urandom import randint
import config
from speaker import Speaker

VERSION = "1.1.0"
print("06-simon-game.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
TOP_PIXEL = config.TOP_PIXEL
BRIGHTNESS = config.BRIGHTNESS
MATCH_GOAL = config.MATCH_GOAL
CHANCES = config.CHANCES
TURN_TIMEOUT_MS = config.TURN_TIMEOUT_MS
BUTTON_PINS = (config.RED_BUTTON_PIN, config.GREEN_BUTTON_PIN,
               config.BLUE_BUTTON_PIN, config.YELLOW_BUTTON_PIN)

# the four buttons inside the ring are numbered clockwise from the top left
# (the program calls each button's place a "corner")
RED, GREEN, BLUE, YELLOW = 0, 1, 2, 3
CORNERS = (RED, GREEN, BLUE, YELLOW)
COLORS = ((255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 170, 0))
# the first ring position (counted clockwise from the top) of each quarter
QUARTER_START = (18, 0, 6, 12)
QUARTER = NUMBER_PIXELS // 4
# one note for each color: together they make a C major chord
FREQUENCIES = (659, 784, 523, 1047)

# hold two buttons to change something
GOAL_COMBOS = (
    ((RED, YELLOW), 3),
    ((RED, GREEN), 5),
    ((GREEN, BLUE), 10),
    ((BLUE, YELLOW), 15),
)
VOLUME_COMBO = (RED, BLUE)
FREE_PLAY_COMBO = (GREEN, YELLOW)
VOLUMES = (15, 40, 70)

PRAISE = ("sounds/great-job.wav", "sounds/good-job.wav",
          "sounds/amazing.wav")

DEBOUNCE_MS = 25
MIN_NOTE_MS = 150         # a quick tap still makes a note this long
IDLE_SLEEP_MS = 180000    # lights out after 3 minutes with no presses

OFF = (0, 0, 0)

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)
buttons = [Pin(pin, Pin.IN, Pin.PULL_UP) for pin in BUTTON_PINS]
speaker = Speaker()
notes = []

goal = MATCH_GOAL


def make_notes():
    """Work out the four notes at the current loudness."""
    notes.clear()
    for freq in FREQUENCIES:
        notes.append(speaker.note(freq))


# ------------------------------------------------------------------ lights

def show():
    """Send the colors to the ring. The short pause lets the pixels take
    in the new colors before anything else is sent."""
    strip.write()
    sleep_ms(1)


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


def fill_quarter(corner, amount):
    color = color_of(COLORS[corner], amount)
    for i in range(QUARTER):
        set_position(QUARTER_START[corner] + i, color)


def show_quarters(amount, lit=None):
    """All four quarters at amount, with one of them (lit) at full."""
    for corner in CORNERS:
        fill_quarter(corner, 1.0 if corner == lit else amount)
    show()


def show_one(corner):
    """Light one quarter and turn off the rest."""
    strip.fill(OFF)
    fill_quarter(corner, 1.0)
    show()


def clear():
    strip.fill(OFF)
    show()


def show_count(count, color):
    """Light count pixels, clockwise from the top."""
    strip.fill(OFF)
    for position in range(min(count, NUMBER_PIXELS)):
        set_position(position, color_of(color))
    show()


# ----------------------------------------------------------------- buttons

down = [False, False, False, False]
changed_at = [ticks_ms()] * 4


def poll():
    """Read the buttons. Returns a list of the ones just pressed."""
    pressed = []
    now = ticks_ms()
    for corner in CORNERS:
        is_down = buttons[corner].value() == 0
        if (is_down != down[corner]
                and ticks_diff(now, changed_at[corner]) > DEBOUNCE_MS):
            down[corner] = is_down
            changed_at[corner] = now
            if is_down:
                pressed.append(corner)
    return pressed


def held():
    return [corner for corner in CORNERS if down[corner]]


def wait_for_release():
    """Wait until every button is up, so old presses are forgotten."""
    poll()
    while held():
        sleep_ms(5)
        poll()


def gather_buttons():
    """After a first press, collect every button held before they are all
    let go. This is how two buttons pressed together are noticed."""
    seen = set(held())
    while held():
        sleep_ms(5)
        poll()
        seen.update(held())
    return seen


def play_while_held(corner):
    """Light a quarter and sound its note for as long as it is held."""
    note = notes[corner]
    show_one(corner)
    started = ticks_ms()
    speaker.write(note.attack)
    new_press = []
    while True:
        new_press = poll()
        if new_press:
            break
        if not down[corner] and ticks_diff(ticks_ms(), started) >= MIN_NOTE_MS:
            break
        if len(held()) >= 2 and ticks_diff(ticks_ms(), started) > 1000:
            break
        if speaker.queued_ms() < 40:
            speaker.write(note.loop)
        sleep_ms(2)
    speaker.write(note.release)
    clear()
    return new_press


# ------------------------------------------------------------------ sounds

def jingle(corners, ms=120):
    """A little tune made from the four notes, with lights."""
    for corner in corners:
        show_one(corner)
        speaker.play(notes[corner], ms)
    clear()


def say(path, animate, backup=(RED, GREEN, YELLOW)):
    """Play a recording with lights. With no recording, play a jingle."""
    step = [0]

    def each_block():
        animate(step[0])
        step[0] += 1

    if not speaker.play_wav(path, each_block):
        jingle(backup)
    clear()


def buzz():
    low = speaker.note(196)
    lower = speaker.note(147)
    speaker.play(low, 200)
    speaker.play(lower, 450)


# -------------------------------------------------------------- animations

def rainbow_frame(step):
    for position in range(NUMBER_PIXELS):
        set_position(position,
                     color_of(wheel(position * 256 // NUMBER_PIXELS
                                    - step * 12)))
    show()


def sparkle_frame(step):
    strip.fill(OFF)
    for n in range(8):
        strip[randint(0, NUMBER_PIXELS - 1)] = color_of(wheel(randint(0, 255)))
    if step % 2 == 0:
        strip[randint(0, NUMBER_PIXELS - 1)] = color_of((255, 255, 255))
    show()


def voice_frame(step):
    """A white dot circling while the box talks."""
    strip.fill(OFF)
    for tail in range(4):
        set_position(step - tail, color_of((255, 255, 255), 1.0 / (1 + tail * 2)))
    show()


def comet_spinner():
    """The power-on show: a rainbow comet goes three times around, faster
    and faster, while the pitch climbs."""
    TAIL = 10
    steps = NUMBER_PIXELS * 3
    beeps = [speaker.note(freq) for freq in (523, 659, 784, 1047)]
    for step in range(steps):
        strip.fill(OFF)
        for tail in range(TAIL):
            amount = (TAIL - tail) / TAIL
            set_position(step - tail,
                         color_of(wheel(step * 10 - tail * 12), amount * amount))
        show()
        if step % (NUMBER_PIXELS // 2) == 0:
            beep = beeps[min(3, step * 4 // steps)]
            speaker.write(beep.attack)
            speaker.write(beep.release)
        sleep_ms(max(12, 40 - step // 2))
    clear()


def fireworks(frames):
    for step in range(frames):
        if step % 12 < 6:
            sparkle_frame(step)
        else:
            rainbow_frame(step)
        sleep_ms(60)
    clear()


# -------------------------------------------------------------------- game

def choose_goal(new_goal):
    """Show the new goal as that many white pixels, counting up."""
    global goal
    goal = new_goal
    print("Match", goal, "patterns to win")
    tick = speaker.note(1047)
    for count in range(1, goal + 1):
        show_count(count, (255, 255, 255))
        speaker.play(tick, 60)
        sleep_ms(30)
    sleep_ms(700)
    clear()


def change_volume():
    """Step through quiet, medium and loud."""
    louder = [v for v in VOLUMES if v > speaker.volume]
    speaker.volume = louder[0] if louder else VOLUMES[0]
    print("Volume", speaker.volume)
    make_notes()
    level = sum(1 for v in VOLUMES if v <= speaker.volume)
    show_count(level * NUMBER_PIXELS // len(VOLUMES), (0, 255, 255))
    for n in range(level):               # 1, 2 or 3 beeps
        speaker.play(notes[GREEN], 120)
        sleep_ms(60)
    sleep_ms(400)
    clear()


def free_play():
    """A four-note piano. Hold any two buttons for a second to leave."""
    print("Free play")
    jingle((RED, GREEN, BLUE, YELLOW), 90)
    wait_for_release()
    pressed = []
    while True:
        if pressed:
            pressed = play_while_held(pressed[-1])
            if not pressed and len(held()) >= 2:
                break
        else:
            sleep_ms(5)
            pressed = poll()
    jingle((YELLOW, BLUE, GREEN, RED), 90)
    wait_for_release()


def apply_combo(pressed):
    """Do what a pair of buttons asks for. pressed is a set of corners."""
    if pressed == set(VOLUME_COMBO):
        change_volume()
    elif pressed == set(FREE_PLAY_COMBO):
        free_play()
    else:
        for corners, new_goal in GOAL_COMBOS:
            if pressed == set(corners):
                choose_goal(new_goal)


def wait_to_start():
    """Gently glow until a single button starts a game."""
    wait_for_release()
    idle_since = ticks_ms()
    step = 0
    while True:
        if poll():
            pressed = gather_buttons()
            if step < 0:            # the first press only wakes the lights
                step = 0
            elif len(pressed) == 1:
                return
            else:
                apply_combo(pressed)
                wait_for_release()
            idle_since = ticks_ms()
        elif ticks_diff(ticks_ms(), idle_since) > IDLE_SLEEP_MS:
            if step >= 0:
                clear()
                step = -1           # -1 means asleep
        else:
            # breathe: brightness goes up and down, one quarter at a time
            wave = abs((step % 80) - 40) / 40
            show_quarters(0.08 + 0.3 * wave, lit=None)
            step += 1
        sleep_ms(40)


def play_pattern(pattern):
    """Show the pattern. It goes faster as it gets longer."""
    on_ms = max(220, 520 - 40 * len(pattern))
    gap_ms = max(80, 250 - 20 * len(pattern))
    for corner in pattern:
        show_one(corner)
        speaker.play(notes[corner], on_ms)
        clear()
        sleep_ms(gap_ms)


def player_turn(pattern):
    """Listen to the player. Returns None if they got every step right.
    After a wrong press or a long wait, returns the color they missed."""
    wait_for_release()
    pressed = []
    for wanted in pattern:
        if not pressed:
            show_quarters(0.1)        # all four glow softly: your turn
            waiting_since = ticks_ms()
            while not pressed:
                if ticks_diff(ticks_ms(), waiting_since) > TURN_TIMEOUT_MS:
                    print("  too slow")
                    return wanted
                sleep_ms(5)
                pressed = poll()
        corner = pressed.pop(0)
        if corner != wanted:
            return wanted
        pressed += play_while_held(corner)
    return None


def show_mistake(wanted):
    """Buzz, then blink the color that should have come next."""
    clear()
    buzz()
    sleep_ms(250)
    for n in range(3):
        show_one(wanted)
        speaker.play(notes[wanted], 200)
        clear()
        sleep_ms(150)


def celebrate_win():
    print("You WON!")
    jingle((BLUE, RED, GREEN, YELLOW, GREEN, YELLOW), 110)
    say("sounds/you-won.wav", rainbow_frame,
        backup=(BLUE, BLUE, RED, GREEN, YELLOW))
    fireworks(100)


def play_game():
    pattern = []
    matched = 0
    mistakes = 0
    praise = None
    clear()
    sleep_ms(500)
    while matched < goal:
        if len(pattern) == matched:           # time for a longer pattern
            pattern.append(randint(0, 3))
        print("Round", matched + 1, "of", goal)
        play_pattern(pattern)
        missed = player_turn(pattern)
        if missed is None:
            matched += 1
            sleep_ms(250)
            if matched < goal:
                # pick praise that is different from last time
                choices = [p for p in PRAISE if p != praise]
                praise = choices[randint(0, len(choices) - 1)]
                say(praise, sparkle_frame)
                show_count(matched, (0, 255, 0))    # how far you have come
                sleep_ms(900)
                clear()
                sleep_ms(300)
        else:
            mistakes += 1
            show_mistake(missed)          # show them the right color
            if mistakes >= CHANCES:
                print("Game over. You matched", matched)
                show_count(matched, (255, 255, 255))
                sleep_ms(2000)
                say("sounds/try-again.wav", voice_frame,
                    backup=(YELLOW, GREEN, BLUE))
                return
            say("sounds/try-again.wav", voice_frame,
                backup=(YELLOW, GREEN, BLUE))
            sleep_ms(400)
    celebrate_win()


def main():
    make_notes()
    clear()
    poll()
    sleep_ms(50)
    poll()
    held_at_start = set(held())      # two buttons held while switching on

    comet_spinner()
    sleep_ms(600)
    say("sounds/match.wav", voice_frame, backup=(RED, GREEN, BLUE, YELLOW))

    if len(held_at_start) == 2:
        apply_combo(held_at_start)

    while True:
        wait_to_start()
        play_game()


main()
