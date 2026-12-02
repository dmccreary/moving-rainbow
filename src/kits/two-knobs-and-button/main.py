# Lab 20: Main Template (All Modes)
# Filename: 20-main-template.py
# Version: 1.3.0
#
# The Pico's onboard LED (GPIO25) flashes every 1/2 second the whole time
# this program is running, in every mode - a heartbeat that shows the
# program has not frozen or crashed. Pixel 0 of the strip flashes white
# along with it, but only until you turn either knob for the first time;
# after that, pixel 0 belongs entirely to whatever mode is running.
#
# A state machine with eleven light patterns (modes 0-10). Press the
# standalone button (GPIO15) to move to the next mode; it wraps back to
# mode 0 after mode 10. In every mode, Knob 1 is the color and Knob 2 is
# whatever else that mode needs (position, speed, or brightness).
#
#   Mode 0  Color Wheel + Move   - Knob 1: color, Knob 2: pixel position
#   Mode 1  Comet                - Knob 1: color, Knob 2: speed
#   Mode 2  Fire                 - Knob 1: red-orange-yellow, Knob 2: brightness
#   Mode 3  Theater Chase        - Knob 1: color, Knob 2: speed
#   Mode 4  Rainbow Cycle        - Knob 1: color offset, Knob 2: speed
#   Mode 5  Scanner (Cylon eye)  - Knob 1: color, Knob 2: speed
#   Mode 6  Twinkle              - Knob 1: color, Knob 2: speed
#   Mode 7  Color Wipe           - Knob 1: color, Knob 2: speed
#   Mode 8  Breathing            - Knob 1: color, Knob 2: speed
#   Mode 9  Ripple               - Knob 1: color, Knob 2: speed
#   Mode 10 Moving Band          - Knob 1: color, Knob 2: speed
#
# Both knobs are read with the same debounced read_knob() as earlier
# labs: clockwise lowers a value, counterclockwise raises it. Knob 1's
# position (0-19 clicks, one full turn) always maps to the same color
# wheel position, so turning it feels the same no matter which mode you
# are in - only Mode 2 reads that position through a different color
# function (red-orange-yellow instead of the full wheel).
#
# The button and the knobs are handled independently of the light
# patterns: the button uses an interrupt so a press is never missed, and
# every mode's animation is timed with ticks_ms() instead of sleep(), so
# turning a knob stays responsive even in a slow-moving pattern.

import math
from machine import Pin
from neopixel import NeoPixel
from utime import ticks_ms, ticks_diff, sleep_ms
from urandom import randint
import config

print("Lab 20: Main Template (version 1.3.0)")

# hardware settings from config.py
NEOPIXEL_PIN = config.NEOPIXEL_PIN
NUMBER_PIXELS = config.NUMBER_PIXELS
ROTARY_ENCODER_1_PIN_A = config.ROTARY_ENCODER_1_PIN_A
ROTARY_ENCODER_1_PIN_B = config.ROTARY_ENCODER_1_PIN_B
ROTARY_ENCODER_2_PIN_A = config.ROTARY_ENCODER_2_PIN_A
ROTARY_ENCODER_2_PIN_B = config.ROTARY_ENCODER_2_PIN_B
BUTTON_PIN = config.BUTTON_PIN
BRIGHTNESS = config.BRIGHTNESS

strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

# Encoder pins
a1 = Pin(ROTARY_ENCODER_1_PIN_A, Pin.IN, Pin.PULL_UP)
b1 = Pin(ROTARY_ENCODER_1_PIN_B, Pin.IN, Pin.PULL_UP)
a2 = Pin(ROTARY_ENCODER_2_PIN_A, Pin.IN, Pin.PULL_UP)
b2 = Pin(ROTARY_ENCODER_2_PIN_B, Pin.IN, Pin.PULL_UP)
last_a1 = a1.value()
last_a2 = a2.value()

# The mode button
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)

# The LED built onto the Pico board (not set in config.py) and pixel 0 of
# the strip are a heartbeat that flashes together, in every mode, the
# whole time this program is running - a sign it has not frozen or crashed.
BUILT_IN_LED_PIN = 25
builtin_led = Pin(BUILT_IN_LED_PIN, Pin.OUT)
HEARTBEAT_MS = 500
HEARTBEAT_COLOR = (int(255 * BRIGHTNESS),) * 3    # dim white
heartbeat_next = 0

DEBOUNCE_MS = 5          # knob contact settle time - see Lab 03
BUTTON_DEBOUNCE_MS = 200  # button debounce - see Lab 07


# Check one knob for a click (see Lab 03 and Lab 04 for how this works).
# Returns the new last_a and a direction: -1 clockwise, +1 counterclockwise,
# or 0 for no click.
def read_knob(pin_a, pin_b, last_a):
    current_a = pin_a.value()
    if current_a != last_a and current_a == 0:
        sleep_ms(DEBOUNCE_MS)
        if pin_a.value() == 0:
            if pin_b.value() != 0:
                return current_a, -1    # clockwise
            else:
                return current_a, 1     # counterclockwise
    return current_a, 0


# The color wheel: position 0-255 in, an (r, g, b) color out (see Lab 04)
def color_wheel(pos):
    pos = pos % 256
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    elif pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    else:
        pos -= 170
        return (pos * 3, 0, 255 - pos * 3)


# Fire colors only: position 0-255 in, red (0) through orange to yellow
# (255) out. Unlike color_wheel(), this never passes through green/blue.
def fire_color(pos):
    pos = pos % 256
    if pos < 128:
        green = (pos * 140) // 127
    else:
        pos -= 128
        green = 140 + (pos * (255 - 140)) // 127
    return (255, green, 0)


def scale_color(color, scale):
    return (int(color[0] * scale), int(color[1] * scale), int(color[2] * scale))


MODE_COUNT = 11
MODE_NAMES = (
    "Color Wheel + Move", "Comet", "Fire", "Theater Chase", "Rainbow Cycle",
    "Scanner", "Twinkle", "Color Wipe", "Breathing", "Ripple", "Moving Band",
)

# This kit's encoders have 20 click positions (detents) per full turn
# (see Lab 04). Mapping a 0-19 click count onto a value's whole range
# makes one full turn of the knob go all the way from one end to the
# other, in every mode.
CLICKS_PER_TURN = 20


def click_to_hue(click):
    return (click * 256) // CLICKS_PER_TURN


def clamp_click(click, delta):
    return max(0, min(click + delta, CLICKS_PER_TURN - 1))


# Knob 2, turned into a per-frame delay in milliseconds: click 0 is the
# slowest (240ms/frame), click 19 is the fastest (about 30ms/frame).
def speed_to_delay_ms(click):
    return 240 - click * 11


# Knob 2 in Mode 2 only: click 0 is the dimmest flicker ceiling (1, the
# minimum allowed) and click 19 is the brightest (128, the maximum allowed).
def brightness_ceiling(click):
    return 1 + (click * 127) // (CLICKS_PER_TURN - 1)


FIRE_FRAME_MS = 80                           # how often the fire flickers
COMET_LEVELS = (255, 128, 64, 32, 16, 8, 4, 2, 1)
COMET_LEVEL_COUNT = len(COMET_LEVELS)
BAND_WIDTH = 3                                # pixels wide in Mode 10
RIPPLE_MAX_SIZE = min(5, NUMBER_PIXELS // 2 - 1)

# --- Shared state ---------------------------------------------------------
mode = 0
mode_changed = True     # draw mode 0's starting frame right away

knobs_touched = False    # pixel 0 stops flashing white once either knob moves

knob1_click = 0          # Knob 1: shared color position (0-19), every mode
m0_position = 0          # Knob 2 in Mode 0: which pixel is lit

# Knob 2 in every other mode: a 0-19 click count, meaning speed (or, in
# Mode 2, brightness). Index 0 is unused since Mode 0 uses m0_position.
knob2_click = [0, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]

next_frame = [0] * MODE_COUNT    # ticks_ms() when each mode may draw again
anim_step = [0] * MODE_COUNT     # a general-purpose, ever-increasing counter

m6_levels = [0] * NUMBER_PIXELS  # Mode 6 (twinkle): current level of each pixel
m8_phase = 0.0                   # Mode 8 (breathing): position on the sine wave
m9_start = NUMBER_PIXELS // 2    # Mode 9 (ripple): center of the current ripple


# The button's interrupt handler - just record the new mode and let the
# main loop do the (slower) work of clearing the strip and printing.
def button_pressed(pin):
    global mode, mode_changed, last_button_time
    now = ticks_ms()
    if ticks_diff(now, last_button_time) > BUTTON_DEBOUNCE_MS:
        mode = (mode + 1) % MODE_COUNT
        mode_changed = True
        last_button_time = now


last_button_time = 0
button.irq(trigger=Pin.IRQ_FALLING, handler=button_pressed)

print("Press the button to change modes. Mode 0:", MODE_NAMES[0])

while True:
    last_a1, delta1 = read_knob(a1, b1, last_a1)
    last_a2, delta2 = read_knob(a2, b2, last_a2)
    now = ticks_ms()

    if delta1 or delta2:
        knobs_touched = True    # pixel 0's white flash is done for good

    if ticks_diff(now, heartbeat_next) >= 0:
        builtin_led.toggle()
        # pixel 0 flashes in step with the onboard LED, on top of
        # whatever the current mode is drawing there - but only until
        # the user turns a knob for the first time
        if not knobs_touched:
            strip[0] = HEARTBEAT_COLOR if builtin_led.value() else (0, 0, 0)
            strip.write()
        heartbeat_next = now + HEARTBEAT_MS

    if mode_changed:
        strip.fill((0, 0, 0))
        strip.write()
        print("Mode", mode, "-", MODE_NAMES[mode])
        mode_changed = False

    if delta1:
        knob1_click = (knob1_click + delta1) % CLICKS_PER_TURN

    if delta2:
        if mode == 0:
            m0_position = (m0_position + delta2) % NUMBER_PIXELS
        else:
            knob2_click[mode] = clamp_click(knob2_click[mode], delta2)

    if delta1 or delta2:
        print("knob1_click:", knob1_click, " knob2:",
              m0_position if mode == 0 else knob2_click[mode])

    hue_pos = click_to_hue(knob1_click)

    if mode == 0:
        # Mode 0: Color Wheel + Move (exactly Lab 04's behavior)
        if delta1 or delta2:
            strip.fill((0, 0, 0))
            strip[m0_position] = scale_color(color_wheel(hue_pos), BRIGHTNESS)
            strip.write()

    elif mode == 1:
        # Mode 1: Comet - a bright head with a fading tail
        if ticks_diff(now, next_frame[1]) >= 0:
            color = color_wheel(hue_pos)
            strip.fill((0, 0, 0))
            for i in range(COMET_LEVEL_COUNT):
                idx = (anim_step[1] - i) % NUMBER_PIXELS
                scale = (COMET_LEVELS[i] / 255) * BRIGHTNESS
                strip[idx] = scale_color(color, scale)
            strip.write()
            anim_step[1] = (anim_step[1] + 1) % NUMBER_PIXELS
            next_frame[1] = now + speed_to_delay_ms(knob2_click[1])

    elif mode == 2:
        # Mode 2: Fire - every pixel flickers, brightness never reaches 0
        if ticks_diff(now, next_frame[2]) >= 0:
            ceiling = brightness_ceiling(knob2_click[2])
            red, green, blue = fire_color(hue_pos)
            for i in range(NUMBER_PIXELS):
                level = randint(1, ceiling)         # 1 to 128, never 0
                scale = level / 255
                strip[i] = (int(red * scale), int(green * scale), int(blue * scale))
            strip.write()
            next_frame[2] = now + FIRE_FRAME_MS

    elif mode == 3:
        # Mode 3: Theater Chase - every 4th pixel lit, marching along
        if ticks_diff(now, next_frame[3]) >= 0:
            color = scale_color(color_wheel(hue_pos), BRIGHTNESS)
            phase = anim_step[3] % 4
            strip.fill((0, 0, 0))
            for i in range(0, NUMBER_PIXELS, 4):
                if i + phase < NUMBER_PIXELS:
                    strip[i + phase] = color
            strip.write()
            anim_step[3] += 1
            next_frame[3] = now + speed_to_delay_ms(knob2_click[3])

    elif mode == 4:
        # Mode 4: Rainbow Cycle - Knob 1 shifts which color sits at pixel 0
        if ticks_diff(now, next_frame[4]) >= 0:
            step = anim_step[4]
            for i in range(NUMBER_PIXELS):
                pixel_hue = (hue_pos + step + i * (256 // NUMBER_PIXELS)) % 256
                strip[i] = scale_color(color_wheel(pixel_hue), BRIGHTNESS)
            strip.write()
            anim_step[4] = (step + 4) % 256
            next_frame[4] = now + speed_to_delay_ms(knob2_click[4])

    elif mode == 5:
        # Mode 5: Scanner - a Cylon-eye style sweep, back and forth
        if ticks_diff(now, next_frame[5]) >= 0:
            color = color_wheel(hue_pos)
            period = 2 * (NUMBER_PIXELS - 1)
            t = anim_step[5] % period
            center = t if t <= NUMBER_PIXELS - 1 else period - t
            strip.fill((0, 0, 0))
            for i in range(NUMBER_PIXELS):
                distance = abs(i - center)
                if distance == 0:
                    strip[i] = scale_color(color, BRIGHTNESS)
                elif distance == 1:
                    strip[i] = scale_color(color, BRIGHTNESS * 0.35)
                elif distance == 2:
                    strip[i] = scale_color(color, BRIGHTNESS * 0.1)
            strip.write()
            anim_step[5] += 1
            next_frame[5] = now + speed_to_delay_ms(knob2_click[5])

    elif mode == 6:
        # Mode 6: Twinkle - random pixels flash and fade
        if ticks_diff(now, next_frame[6]) >= 0:
            color = color_wheel(hue_pos)
            for i in range(NUMBER_PIXELS):
                m6_levels[i] = (m6_levels[i] * 2) // 3    # fade toward 0
            m6_levels[randint(0, NUMBER_PIXELS - 1)] = 255
            for i in range(NUMBER_PIXELS):
                scale = (m6_levels[i] / 255) * BRIGHTNESS
                strip[i] = scale_color(color, scale)
            strip.write()
            next_frame[6] = now + speed_to_delay_ms(knob2_click[6])

    elif mode == 7:
        # Mode 7: Color Wipe - fill the strip, pause, then start over
        if ticks_diff(now, next_frame[7]) >= 0:
            color = scale_color(color_wheel(hue_pos), BRIGHTNESS)
            lit = anim_step[7] % (NUMBER_PIXELS + 4)    # the +4 is a pause at full
            strip.fill((0, 0, 0))
            for i in range(min(lit, NUMBER_PIXELS)):
                strip[i] = color
            strip.write()
            anim_step[7] += 1
            next_frame[7] = now + speed_to_delay_ms(knob2_click[7])

    elif mode == 8:
        # Mode 8: Breathing - the whole strip fades in and out
        if ticks_diff(now, next_frame[8]) >= 0:
            m8_phase = (m8_phase + 0.05 + knob2_click[8] * 0.01) % (2 * math.pi)
            wave = (math.sin(m8_phase) + 1) / 2
            color = color_wheel(hue_pos)
            strip.fill(scale_color(color, wave * BRIGHTNESS))
            strip.write()
            next_frame[8] = now + 20

    elif mode == 9:
        # Mode 9: Ripple - a pulse grows outward, then starts somewhere new
        if ticks_diff(now, next_frame[9]) >= 0:
            color = scale_color(color_wheel(hue_pos), BRIGHTNESS)
            size = anim_step[9]
            strip.fill((0, 0, 0))
            if m9_start - size >= 0:
                strip[m9_start - size] = color
            if m9_start + size < NUMBER_PIXELS:
                strip[m9_start + size] = color
            strip.write()
            if size >= RIPPLE_MAX_SIZE:
                anim_step[9] = 0
                m9_start = randint(RIPPLE_MAX_SIZE, NUMBER_PIXELS - 1 - RIPPLE_MAX_SIZE)
            else:
                anim_step[9] += 1
            next_frame[9] = now + speed_to_delay_ms(knob2_click[9])

    elif mode == 10:
        # Mode 10: Moving Band - a solid block of color slides along
        if ticks_diff(now, next_frame[10]) >= 0:
            color = scale_color(color_wheel(hue_pos), BRIGHTNESS)
            strip.fill((0, 0, 0))
            for w in range(BAND_WIDTH):
                strip[(anim_step[10] + w) % NUMBER_PIXELS] = color
            strip.write()
            anim_step[10] += 1
            next_frame[10] = now + speed_to_delay_ms(knob2_click[10])
