# Halloween 60-Pixel Costume Kit — Lab Progression

A wearable NeoPixel project for teaching computational thinking. One
60-pixel WS2812B strip, one push button, and a Raspberry Pi Pico — sewn
or taped into a costume and run from a USB battery pack. Every lab runs
standalone in Thonny and imports `config.py` for the hardware pins.

## Hardware (see `config.py`)

| Part | GPIO Pin | Notes |
|------|----------|-------|
| NeoPixel strip (60 pixels) | 0 | `NEOPIXEL_PIN`, `NUMBER_PIXELS` |
| Push button | 15 | `BUTTON_PIN`, wired to GND, uses the internal pull-up |

Power comes from a **USB battery pack** plugged into the Pico's own USB
connector — there is no battery holder or power switch in this kit.
`BRIGHTNESS` in `config.py` is set to `0.25` (one quarter) because 60
pixels at full brightness can pull more than 3 amps, which is too much
for most USB power banks. Keep it at `0.3` or lower on battery power.

## Uploading the Code

Use the `upload-code.sh` script to copy every lab onto the Pico:

```bash
./upload-code.sh
```

> **Quit or disconnect Thonny first.** Only one program can use the
> Pico's serial port at a time. If Thonny is still connected, the
> upload fails with *"failed to access ... (it may be in use by another
> program)"*. In Thonny, click **Stop/Restart** then **Run →
> Disconnect**, or just quit Thonny, then run the script again.

## Checking the Wiring

`02-probe.py` is a hardware probe: it checks `config.py`, the button,
and the strip, and ends with `TEST PASS` or `TEST FAIL`. Run it from
Thonny, or from a computer with the Pico plugged in:

```bash
./run-probe.sh
```

## The Labs

### Diagnostics — does the hardware work?

| Lab | File | What it teaches |
|-----|------|------------------|
| 01 | `01-blink-onboard-led.py` | First check: blink the Pico's own LED, no wiring needed |
| 02 | `02-probe.py` | A full hardware probe: config, pin levels, strip, and button |
| 03 | `03-blink-first-pixel.py` | Blink the first pixel on the strip |
| 04 | `04-move-pixel.py` | Move one pixel down the whole strip |
| 05 | `05-button-test.py` | Read the button and print its value |

### Patterns — eleven Halloween light shows

| Lab | File | What it teaches |
|-----|------|------------------|
| 06 | `06-orange-and-purple-chase.py` | Two comets with fading tails, moving opposite directions |
| 07 | `07-pumpkin-glow.py` | The whole strip breathes with a sine-like brightness ramp |
| 08 | `08-candy-corn.py` | Striped colors that slide using `//` and `%` |
| 09 | `09-spooky-sparkle.py` | Random sparks that fade out each step |
| 10 | `10-ghost-drift.py` | A squared fade curve and a bounce off both ends |
| 11 | `11-monster-eyes.py` | A list of independent timers, one per pair of eyes |
| 12 | `12-blood-drip.py` | A simple physics model: growing, falling, pooling, draining |
| 13 | `13-bat-swarm.py` | Several objects with their own speed, each wrapping with `%` |
| 14 | `14-cauldron-bubbles.py` | A growing and shrinking list of active bubbles |
| 15 | `15-jack-o-lantern-fire.py` | The classic "fire" heat-diffusion algorithm |
| 16 | `16-lightning-storm.py` | A state machine: calm, flash, dark, glow |

### Capstone — every pattern, one button

| Lab | File | What it teaches |
|-----|------|------------------|
| 20 | `20-main-template.py` | All eleven patterns in one program. Mode 0 auto-cycles every 10 seconds; the button advances through modes 1-11 and back to 0. Intended to become the kit's `main.py` so the costume starts its own light show on power-up. |

## Teaching Arc

1. **Diagnostics (01-05):** confirm the Pico, the strip, and the button
   all work before building anything that depends on them.
2. **Patterns (06-16):** each lab adds one computational-thinking idea —
   decomposition (one job per pixel), state (remembering what happened
   last step), lists of independent objects, and state machines.
3. **Capstone (20):** combine every pattern into one mode machine driven
   by a single button, with a non-blocking auto mode built on
   `ticks_ms`/`ticks_diff` instead of long `sleep()` calls.
