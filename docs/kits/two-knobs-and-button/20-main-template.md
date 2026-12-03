# Lab 20: Main Template (All Modes)

This program puts eleven light patterns into one kit. The standalone
button steps to the next mode, wrapping back to mode 0 after mode 10. In
every mode, Knob 1 picks the color and Knob 2 controls whatever else that
mode needs.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    This is it, the full kit! Every idea from the earlier labs — knobs,
    debouncing, interrupts — comes together in one program.

**Program file:** [`20-main-template.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-knobs-and-button/20-main-template.py)

## What You'll Learn

- Build a **state machine** with many modes in one program
- Time an animation with `ticks_ms()` instead of `sleep()`, so the knobs
  stay responsive even during a slow-moving pattern
- Share one knob reading across every mode, while giving each mode its
  own meaning for the other knob
- Run the program on its own as `main.py`

## What You'll Need

- Your finished kit with the strip, both knobs and the standalone button
- All the lab files uploaded with `./upload-code.sh`

## The Program

The button's interrupt only records which mode you're in. The main loop
reads both knobs, then draws whichever mode is active.

```python
--8<-- "src/kits/two-knobs-and-button/20-main-template.py"
```

The onboard LED, and pixel 0 of the strip, flash together every half
second until you touch either knob for the first time — after that,
pixel 0 belongs entirely to whatever mode is running.

## The Modes

| Mode | Pattern | Knob 1 | Knob 2 |
|------|---------|--------|--------|
| 0 | Color Wheel + Move ([Lab 4](04-wheel-move.md)) | Color | Pixel position |
| 1 | Comet | Color | Speed |
| 2 | Fire | Red → orange → yellow | Brightness (1 to 128, never 0) |
| 3 | Theater Chase | Color | Speed |
| 4 | Rainbow Cycle | Color offset | Speed |
| 5 | Scanner (Cylon eye) | Color | Speed |
| 6 | Twinkle | Color | Speed |
| 7 | Color Wipe | Color | Speed |
| 8 | Breathing | Color | Speed |
| 9 | Ripple | Color | Speed |
| 10 | Moving Band | Color | Speed |

## How It Works

Knob 1's position (0 to 19 clicks, one full turn — see
[Lab 4](04-wheel-move.md)) is shared by every mode, so turning it feels
the same no matter which mode you're in. Only Mode 2 reads that same
position through a different function, `fire_color()`, which only ever
returns red, orange or yellow — never green or blue.

Knob 2 means something different in almost every mode, so each mode keeps
its own `knob2_click` entry: a pixel position in Mode 0, a brightness
ceiling in Mode 2, and a speed everywhere else. `speed_to_delay_ms()`
turns a speed click into a pause between animation frames — slower clicks
mean a longer pause.

Every mode is timed with `ticks_diff(now, next_frame[mode]) >= 0` instead
of `sleep()`. A `sleep()` would freeze the whole program, including the
knob and button reading, until it finished. Checking the clock instead
means a knob turn is read the instant it happens, even in the middle of a
slow-moving pattern.

Mode 2's fire never goes fully dark on any pixel: `randint(1, ceiling)`
always picks a number of at least 1, so even the dimmest flicker is
still a little bit lit.

The button's own `irq()` only sets `mode` and a `mode_changed` flag — it
does not touch the strip. Changing pixels takes longer than an interrupt
should run, so the main loop does that work on its next pass instead.

## Try It Yourself

1. Add a twelfth mode of your own, and add one line to call it from the
   `while True:` loop.
2. Change `HEARTBEAT_MS` to make the onboard LED blink faster or slower.

## Check Your Understanding

1. Why do all eleven modes share the same Knob 1 click count?
2. What problem would `sleep()` cause here that `ticks_ms()` avoids?
3. Why can Mode 2's brightness never reach 0, even at its dimmest
   setting?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You built an eleven-mode light show with two knobs and one button.
    That's a lot of glow for three pins!

## What's Next

Make the kit your own: change a color, add a mode, or go back to the
[kit page](index.md).
